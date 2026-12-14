# Command Center — Sandbox Prototype

> **PROTOTYPE – NOT FOR MERGE.** Built under conditional GO **M0-CGO-001** ([issue #15](https://github.com/sisovin/ai-bos/issues/15)) and work packet **WP-PROTO-CC-001**. M0 stays **NO-GO**, and M1 is **not authorized**. You may not reuse this code in M1 until it has been reviewed against the ADRs approved at that time.
>
> Synthetic data only. No AI provider calls. No deployment. Branch `proto/command-center` only.

Prepared by Claude, acting as AI Technical Lead under GOV-CHG-002. This is AI-generated code. The owner must review it before any reuse.

## What it is

- **backend/**: FastAPI read endpoint `GET /v1/businesses/{business_id}/command-center`. It implements the owner-approved *Command Center Summary* design.
  - Membership and permissions are resolved on the server.
  - Each request reads one `REPEATABLE READ READ ONLY` snapshot.
  - Each section has its own savepoint and timeout.
  - The RLS context is set with `set_config(..., true)` and checked before every section.
  - Section status is `ok`, `not_permitted`, `unavailable` or `disabled`, and is never shown as zero.
- **frontend/**: a Next.js Command center screen that follows the approved UI/UX canvas.
  - Khmer-first draft copy and a synthetic-data banner.
  - Status shown as icon + word + colour.
  - Khmer/Latin digit toggle (KH-03 is still open).
  - A role switcher for comparing the synthetic roles.

## Placeholders (these do NOT decide open blockers)

| Item | Placeholder used | Open item |
|---|---|---|
| Tenant model | Flat tenant → business | AR-01 |
| Role × section matrix | Design section 5 proposal (owner, admin, approver, analyst, auditor, member) | Role catalogue |
| Khmer copy | Draft strings in `frontend/i18n/km.ts` | KH-01 |
| Digits | Toggle, default Khmer | KH-03 |
| Session/auth | Fake dev tokens `dev-<principal>`, stored hashed | Session design |
| KPI values | None calculated | DO-01 |

## Run locally (no Docker)

You need PostgreSQL 16, Python 3.13 and Node 22.

```bash
# database (local, disposable)
createdb aibos_proto
PGSUPER_URL=postgresql://postgres@localhost:5432/aibos_proto \
AIBOS_OWNER_PASSWORD=<local> AIBOS_APP_PASSWORD=<local> \
  bash backend/scripts/init_db.sh

# API
cd backend && python -m venv .venv && .venv/bin/pip install -r requirements.txt
AIBOS_APP_DATABASE_URL=postgresql://aibos_app:<local>@localhost:5432/aibos_proto \
  .venv/bin/uvicorn app.asgi:app --port 8000

# web
cd ../frontend && npm ci && npm run build && npm start   # http://localhost:3000
```

To compare roles, add `?as=dev-approver-a` (or `dev-analyst-a`, `dev-auditor-a`, `dev-member-a`) to the URL. Add `&biz=<id>` to pick a business.

Docker: copy `.env.example` to `.env`, then run `docker compose up --build`. **This has not been run.** There was no Docker daemon in the build environment.

## Tests

- `backend`: run `pytest`. It needs a local Postgres superuser DSN in `TEST_PG_SUPER`, default `postgresql://postgres@127.0.0.1:5433/postgres`. It creates and drops the database `cc_test` and the roles `aibos_owner` and `aibos_app`, so only point it at a throwaway cluster.
- `frontend`: run `npm test` (formatters), `npm run typecheck` and `npm run build`.

Results are recorded in [evidence/TEST-EVIDENCE.md](evidence/TEST-EVIDENCE.md).

## Known gaps (deliberate in this prototype)

- No rate limiter. The design's Redis limiter is not built.
- No tracing spans. Metrics are in-process at `/metrics`.
- No drill-down pages. Navigation links go nowhere.
- There is no automated browser E2E suite. Screenshots only.
- On a phone, the navigation stacks above the content and takes a full screen of height.
