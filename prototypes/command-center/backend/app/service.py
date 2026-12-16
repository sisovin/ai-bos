"""Command center summary: one read-only REPEATABLE READ snapshot per request.

Each section runs under its own SAVEPOINT with a statement timeout, so one slow
or failing section becomes `unavailable` instead of failing the response.
"""
import logging
import time
import uuid

import psycopg
from psycopg import errors as pgerr
from psycopg_pool import ConnectionPool, PoolTimeout

from . import errors, metrics, scope as scope_mod, sections
from .config import Settings

log = logging.getLogger("command_center")


def build_summary(pool: ConnectionPool, settings: Settings, authorization: str | None,
                  business_id: uuid.UUID, window_days: int, wanted: list[str],
                  correlation_id: str, log_ctx: dict) -> dict:
    started = time.monotonic()
    deadline = started + settings.request_deadline_ms / 1000
    try:
        conn_cm = pool.connection(timeout=2)
        conn = conn_cm.__enter__()
    except PoolTimeout:
        errors.raise_(errors.SERVICE_UNAVAILABLE, retry_after=5)
    except psycopg.OperationalError:
        errors.raise_(errors.SERVICE_UNAVAILABLE, retry_after=5)
    try:
        return _run(conn, settings, authorization, business_id, window_days, wanted,
                    correlation_id, log_ctx, deadline)
    except psycopg.OperationalError:
        errors.raise_(errors.SERVICE_UNAVAILABLE, retry_after=5)
    finally:
        try:
            if not conn.closed:
                conn.execute("ROLLBACK")  # read-only: nothing to commit; clears SET LOCAL
        except psycopg.Error:
            pass
        conn_cm.__exit__(None, None, None)


def _run(conn, settings, authorization, business_id, window_days, wanted,
         correlation_id, log_ctx, deadline) -> dict:
    cur = conn.cursor()
    cur.execute("BEGIN ISOLATION LEVEL REPEATABLE READ READ ONLY")
    principal_id = scope_mod.principal_from_token(cur, authorization)
    log_ctx["principal_id"] = str(principal_id)
    s = scope_mod.resolve(cur, principal_id, business_id)
    log_ctx.update(tenant_id=str(s.tenant_id), business_id=str(s.business_id), role=s.role)

    cur.execute("SELECT now()")  # transaction start time == snapshot time
    as_of = cur.fetchone()[0]
    ctx = {"as_of": as_of, "window_days": window_days, "cap": settings.list_cap}

    out: dict[str, dict] = {}
    section_log: dict[str, dict] = {}
    for name in wanted:
        perm, fn, link = sections.SECTIONS[name]
        t0 = time.monotonic()
        if perm not in s.permissions:
            result = {"status": "not_permitted"}
        elif fn is None or (name == "usage" and not settings.usage_enabled):
            result = {"status": "disabled"}
        elif time.monotonic() >= deadline:
            result = {"status": "unavailable", "error_code": "SECTION_DEADLINE_EXCEEDED"}
        else:
            result = _run_section(cur, name, fn, s, ctx, settings, deadline)
        if link and result["status"] == "ok":
            result["links"] = {"list": link}
        out[name] = result
        dur = time.monotonic() - t0
        metrics.observe_section(name, result["status"], dur)
        section_log[name] = {"status": result["status"], "duration_ms": round(dur * 1000, 1)}

    log_ctx["sections"] = section_log
    log_ctx["as_of"] = sections._ts(as_of)
    return {
        "business_id": str(s.business_id),
        "as_of": sections._ts(as_of),
        "correlation_id": correlation_id,
        "window_days": window_days,
        "sections": out,
    }


def _run_section(cur, name, fn, s, ctx, settings, deadline) -> dict:
    remaining_ms = int((deadline - time.monotonic()) * 1000)
    timeout_ms = max(1, min(settings.section_timeout_ms, remaining_ms))
    cur.execute(f"SAVEPOINT sec_{name}")
    try:
        cur.execute(f"SET LOCAL statement_timeout = {timeout_ms}")
        scope_mod.assert_context(cur, s)
        data = fn(cur, s, ctx)
        cur.execute(f"RELEASE SAVEPOINT sec_{name}")
        return {"status": "ok", "data": data}
    except pgerr.QueryCanceled:
        cur.execute(f"ROLLBACK TO SAVEPOINT sec_{name}")
        return {"status": "unavailable", "error_code": "SECTION_TIMEOUT"}
    except psycopg.OperationalError:
        raise  # connection-level: whole request becomes 503
    except (psycopg.Error, RuntimeError) as exc:
        log.warning("section_error", extra={"section": name, "error_class": type(exc).__name__})
        cur.execute(f"ROLLBACK TO SAVEPOINT sec_{name}")
        return {"status": "unavailable", "error_code": "SECTION_ERROR"}
