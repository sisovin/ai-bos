"""Section queries (design section 8). Each returns plain JSON-safe data.

Every statement predicates on tenant_id AND business_id; RLS repeats the check.
Only counts, ids, states, timestamps and labels are selected: never payload columns.
"""
from datetime import datetime, timezone
from typing import Callable
from zoneinfo import ZoneInfo

import psycopg

from .scope import Scope

PHNOM_PENH = ZoneInfo("Asia/Phnom_Penh")
WORKFLOW_STATES = ["queued", "running", "waiting_for_approval", "needs_review",
                   "succeeded", "failed", "cancelled"]
TERMINAL = ("succeeded", "failed", "cancelled")
AGENT_STATUSES = ["draft", "pending_approval", "active", "suspended", "retired"]


def _ts(v: datetime | None) -> str | None:
    return v.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ") if v else None


def _capped(rows: list, cap: int) -> tuple[list, bool]:
    return rows[:cap], len(rows) > cap


def workflows(cur: psycopg.Cursor, s: Scope, ctx: dict) -> dict:
    cur.execute(
        """SELECT state, count(*) FROM workflow_run
            WHERE tenant_id = %(t)s AND business_id = %(b)s
              AND (state NOT IN ('succeeded','failed','cancelled')
                   OR finished_at >= %(as_of)s - make_interval(days => %(w)s))
            GROUP BY state""",
        {"t": s.tenant_id, "b": s.business_id, "as_of": ctx["as_of"], "w": ctx["window_days"]},
    )
    counts = {st: 0 for st in WORKFLOW_STATES}
    counts.update(dict(cur.fetchall()))
    cur.execute(
        """SELECT id, workflow_name, finished_at, error_code FROM workflow_run
            WHERE tenant_id = %s AND business_id = %s AND state = 'failed'
            ORDER BY finished_at DESC LIMIT %s""",
        (s.tenant_id, s.business_id, ctx["cap"] + 1),
    )
    rows, truncated = _capped(cur.fetchall(), ctx["cap"])
    return {
        "counts": counts,
        "recent_failures": [
            {"run_id": str(r[0]), "workflow_name": r[1], "failed_at": _ts(r[2]), "error_code": r[3]}
            for r in rows
        ],
        "truncated": truncated,
    }


def agents(cur: psycopg.Cursor, s: Scope, ctx: dict) -> dict:
    cur.execute(
        "SELECT status, count(*) FROM agent_version WHERE tenant_id = %s AND business_id = %s GROUP BY status",
        (s.tenant_id, s.business_id),
    )
    counts = {st: 0 for st in AGENT_STATUSES}
    counts.update(dict(cur.fetchall()))
    return {"counts": counts}


def _approval_visibility(s: Scope) -> tuple[str, dict]:
    # Visible-set predicate: counts never include approvals the principal cannot see.
    if "approvals.view_all" in s.permissions:
        return "TRUE", {}
    return "approver_principal_id = %(me)s", {"me": s.principal_id}


def approvals(cur: psycopg.Cursor, s: Scope, ctx: dict) -> dict:
    visible, vparams = _approval_visibility(s)
    params = {"t": s.tenant_id, "b": s.business_id, "me": s.principal_id,
              "as_of": ctx["as_of"], "cap": ctx["cap"] + 1, **vparams}
    cur.execute(
        f"""SELECT count(*),
                   count(*) FILTER (WHERE expires_at <= %(as_of)s + interval '24 hours'),
                   count(*) FILTER (WHERE approver_principal_id = %(me)s)
              FROM approval_request
             WHERE tenant_id = %(t)s AND business_id = %(b)s AND status = 'pending'
               AND expires_at > %(as_of)s AND {visible}""",
        params,
    )
    pending_total, expiring_24h, awaiting_me = cur.fetchone()
    cur.execute(
        f"""SELECT id, action_type, risk, expires_at FROM approval_request
             WHERE tenant_id = %(t)s AND business_id = %(b)s AND status = 'pending'
               AND expires_at > %(as_of)s AND {visible}
             ORDER BY expires_at LIMIT %(cap)s""",
        params,
    )
    rows, truncated = _capped(cur.fetchall(), ctx["cap"])
    return {
        "pending_total": pending_total,
        "expiring_24h": expiring_24h,
        "awaiting_me": awaiting_me,
        "items": [{"approval_id": str(r[0]), "action_type": r[1], "risk": r[2], "expires_at": _ts(r[3])}
                  for r in rows],
        "truncated": truncated,
    }


def _period_bounds(as_of: datetime) -> tuple[datetime, datetime]:
    """Current calendar month in Asia/Phnom_Penh, as UTC bounds."""
    local = as_of.astimezone(PHNOM_PENH)
    start = local.replace(day=1, hour=0, minute=0, second=0, microsecond=0)
    end = start.replace(year=start.year + 1, month=1) if start.month == 12 else start.replace(month=start.month + 1)
    return start.astimezone(timezone.utc), end.astimezone(timezone.utc)


def reports(cur: psycopg.Cursor, s: Scope, ctx: dict) -> dict:
    start, end = _period_bounds(ctx["as_of"])
    cur.execute(
        """SELECT count(*) FILTER (WHERE status = 'in_review'),
                  count(*) FILTER (WHERE status = 'approved' AND approved_at >= %s AND approved_at < %s)
             FROM report_run WHERE tenant_id = %s AND business_id = %s""",
        (start, end, s.tenant_id, s.business_id),
    )
    in_review, approved = cur.fetchone()
    cur.execute(
        """SELECT id, title, status, updated_at FROM report_run
            WHERE tenant_id = %s AND business_id = %s ORDER BY updated_at DESC LIMIT 6""",
        (s.tenant_id, s.business_id),
    )
    rows, truncated = _capped(cur.fetchall(), 5)
    return {
        "in_review": in_review,
        "approved_this_period": approved,
        "period": {"start": _ts(start), "end": _ts(end), "timezone": "Asia/Phnom_Penh"},
        "recent": [{"report_id": str(r[0]), "title": r[1], "status": r[2], "updated_at": _ts(r[3])} for r in rows],
        "truncated": truncated,
    }


def data_findings(cur: psycopg.Cursor, s: Scope, ctx: dict) -> dict:
    cur.execute(
        """SELECT count(*) FILTER (WHERE kind = 'missing'),
                  count(*) FILTER (WHERE kind = 'invalid'),
                  count(DISTINCT import_id)
             FROM data_finding
            WHERE tenant_id = %s AND business_id = %s AND status = 'open'""",
        (s.tenant_id, s.business_id),
    )
    missing, invalid, imports = cur.fetchone()
    return {"missing_count": missing, "invalid_count": invalid, "import_count_with_open_findings": imports}


def audit(cur: psycopg.Cursor, s: Scope, ctx: dict) -> dict:
    cur.execute(
        """SELECT id, occurred_at, actor_ref, action, outcome FROM audit_event
            WHERE tenant_id = %s AND business_id = %s ORDER BY occurred_at DESC LIMIT %s""",
        (s.tenant_id, s.business_id, ctx["cap"] + 1),
    )
    rows, truncated = _capped(cur.fetchall(), ctx["cap"])
    return {
        "events": [{"event_id": str(r[0]), "occurred_at": _ts(r[1]), "actor_ref": r[2],
                    "action": r[3], "outcome": r[4]} for r in rows],
        "truncated": truncated,
    }


# name -> (required permission, query function, list route key)
SECTIONS: dict[str, tuple[str, Callable, str | None]] = {
    "workflows": ("workflows.view", workflows, "workflows.list"),
    "agents": ("agents.view", agents, "agents.list"),
    "approvals": ("approvals.view", approvals, "approvals.list"),
    "reports": ("reports.view", reports, "reports.list"),
    "data_findings": ("data.view", data_findings, "data.findings"),
    "audit": ("audit.view", audit, "audit.list"),
    "usage": ("usage.view", None, None),  # P1: ships disabled
}
