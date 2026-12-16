"""PROTOTYPE (M0-CGO-001 / WP-PROTO-CC-001). Not an M1 service. Synthetic data only."""
import json
import logging
import re
import sys
import time
import uuid

from fastapi import FastAPI, Header, Request
from fastapi.exceptions import RequestValidationError
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse, PlainTextResponse
from psycopg_pool import ConnectionPool

from . import errors, metrics, sections, service
from .config import Settings, load

CORR_RE = re.compile(r"^[A-Za-z0-9-]{8,64}$")


class JsonFormatter(logging.Formatter):
    def format(self, record: logging.LogRecord) -> str:
        base = {"ts": self.formatTime(record, "%Y-%m-%dT%H:%M:%S%z"), "level": record.levelname,
                "msg": record.getMessage()}
        for k in ("route", "status_code", "correlation_id", "tenant_id", "business_id", "principal_id",
                  "role", "duration_ms", "sections", "window_days", "as_of", "section", "error_class"):
            if hasattr(record, k):
                base[k] = getattr(record, k)
        return json.dumps(base, ensure_ascii=False)


def _setup_logging() -> None:
    h = logging.StreamHandler(sys.stdout)
    h.setFormatter(JsonFormatter())
    root = logging.getLogger()
    root.handlers[:] = [h]
    root.setLevel(logging.INFO)


log = logging.getLogger("command_center")


def create_app(settings: Settings | None = None, pool: ConnectionPool | None = None) -> FastAPI:
    _setup_logging()
    settings = settings or load()
    pool = pool or ConnectionPool(settings.database_url, min_size=1, max_size=10,
                                  kwargs={"autocommit": True}, open=True)
    app = FastAPI(title="AI-BOS Command Center (PROTOTYPE)", docs_url="/docs")
    app.state.pool, app.state.settings = pool, settings
    app.add_middleware(CORSMiddleware, allow_origins=["http://localhost:3000"],
                       allow_methods=["GET"], allow_headers=["Authorization", "X-Correlation-Id"],
                       expose_headers=["X-Correlation-Id"])

    @app.middleware("http")
    async def correlation(request: Request, call_next):
        incoming = request.headers.get("x-correlation-id", "")
        request.state.correlation_id = incoming if CORR_RE.match(incoming) else str(uuid.uuid4())
        response = await call_next(request)
        response.headers["X-Correlation-Id"] = request.state.correlation_id
        response.headers["Cache-Control"] = "no-store"
        return response

    def _error(request: Request, status: int, code: str, retry_after: int | None = None) -> JSONResponse:
        headers = {"Retry-After": str(retry_after)} if retry_after else None
        return JSONResponse({"error": {"code": code, "correlation_id": request.state.correlation_id}},
                            status_code=status, headers=headers)

    @app.exception_handler(errors.ApiError)
    async def api_error(request: Request, exc: errors.ApiError):
        return _error(request, exc.status, exc.code, exc.retry_after)

    @app.exception_handler(RequestValidationError)
    async def validation_error(request: Request, exc: RequestValidationError):
        return _error(request, 422, "INVALID_PARAMETER")

    @app.exception_handler(Exception)
    async def unhandled(request: Request, exc: Exception):
        log.error("unhandled", extra={"error_class": type(exc).__name__,
                                      "correlation_id": request.state.correlation_id})
        return _error(request, 500, "INTERNAL_ERROR")

    @app.get("/v1/businesses/{business_id}/command-center")
    def command_center(request: Request, business_id: str, window_days: int = 7,
                       authorization: str | None = Header(default=None)):
        # `sections` is read from the raw query and checked against an explicit allow-list.
        raw_sections = request.query_params.get("sections")
        t0 = time.monotonic()
        log_ctx: dict = {"route": "command_center", "correlation_id": request.state.correlation_id,
                         "window_days": window_days}
        status = 500
        try:
            try:
                biz = uuid.UUID(business_id)
            except ValueError:
                errors.raise_(errors.INVALID_PARAMETER)
            if not 1 <= window_days <= 30:
                errors.raise_(errors.INVALID_PARAMETER)
            wanted = list(sections.SECTIONS)
            if raw_sections:
                wanted = [x.strip() for x in raw_sections.split(",") if x.strip()]
                if not wanted or any(x not in sections.SECTIONS for x in wanted):
                    errors.raise_(errors.INVALID_PARAMETER)
            body = service.build_summary(request.app.state.pool, request.app.state.settings, authorization,
                                         biz, window_days, wanted, request.state.correlation_id, log_ctx)
            status = 200
            return body
        except errors.ApiError as e:
            status = e.status
            raise
        finally:
            dur = time.monotonic() - t0
            metrics.observe_request(f"{status // 100}xx", dur)
            log_ctx["status_code"], log_ctx["duration_ms"] = status, round(dur * 1000, 1)
            unavailable = any(v.get("status") == "unavailable" for v in log_ctx.get("sections", {}).values())
            level = logging.ERROR if status >= 500 else logging.WARNING if (unavailable or status in (403, 404)) else logging.INFO
            log.log(level, "request", extra=log_ctx)

    @app.get("/healthz")
    def healthz():
        return {"status": "ok"}

    @app.get("/readyz")
    def readyz(request: Request):
        try:
            with request.app.state.pool.connection(timeout=2) as c:
                c.execute("SELECT 1")
            return {"status": "ready"}
        except Exception:
            return JSONResponse({"status": "not_ready"}, status_code=503)

    @app.get("/metrics", response_class=PlainTextResponse)
    def metrics_endpoint():
        return metrics.render()

    return app
