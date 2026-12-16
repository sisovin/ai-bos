"""Synthetic seed data for the Command Center prototype (M0-CGO-001).

Deterministic UUIDs (uuid5) so tests can refer to fixed ids. No real data.
Run as the schema owner: python db/seed.py "<owner dsn>"
"""
import hashlib
import sys
import uuid
from datetime import datetime, timedelta, timezone

import psycopg

NS = uuid.UUID("6f1c2b0e-0000-4000-8000-00000000c0de")


def uid(name: str) -> uuid.UUID:
    return uuid.uuid5(NS, name)


# Reference time so seeded data is reproducible relative to "now" at seed time.
NOW = datetime.now(timezone.utc).replace(microsecond=0)

# Placeholder role catalogue = the PROPOSED matrix in the design (section 5).
ROLE_PERMISSIONS = {
    "owner": ["dashboard.view", "workflows.view", "agents.view", "approvals.view",
              "approvals.view_all", "reports.view", "data.view", "audit.view", "usage.view"],
    "admin": ["dashboard.view", "workflows.view", "agents.view", "approvals.view",
              "approvals.view_all", "reports.view", "data.view", "audit.view", "usage.view"],
    "approver": ["dashboard.view", "workflows.view", "approvals.view", "reports.view"],
    "analyst": ["dashboard.view", "workflows.view", "reports.view", "data.view"],
    "auditor": ["dashboard.view", "workflows.view", "agents.view", "reports.view",
                "data.view", "audit.view"],
    "member": [],
}

TENANTS = {"tenant-a": "ក្រុមហ៊ុនសាកល្បង A (synthetic)", "tenant-b": "ក្រុមហ៊ុនសាកល្បង B (synthetic)"}
BUSINESSES = {
    "biz-a1": ("tenant-a", "គ្លីនិកសាកល្បង A1"),
    "biz-a2": ("tenant-a", "គ្លីនិកសាកល្បង A2"),
    "biz-b1": ("tenant-b", "អង្គការសាកល្បង B1"),
}
# principal -> list of (business, role); dev token = "dev-" + principal
PRINCIPALS = {
    "owner-a": [("biz-a1", "owner")],
    "approver-a": [("biz-a1", "approver")],
    "approver2-a": [("biz-a1", "approver")],
    "analyst-a": [("biz-a1", "analyst")],
    "auditor-a": [("biz-a1", "auditor")],
    "member-a": [("biz-a1", "member")],
    "owner-a2": [("biz-a2", "owner")],
    "owner-b": [("biz-b1", "owner")],
}


def token_hash(token: str) -> str:
    return hashlib.sha256(token.encode()).hexdigest()


def seed_business(cur, biz: str, scale: int) -> None:
    tenant, _ = BUSINESSES[biz]
    t, b = uid(tenant), uid(biz)
    states = ["queued", "running", "waiting_for_approval", "needs_review", "succeeded", "failed", "cancelled"]
    for i in range(scale * 14):
        state = states[i % len(states)]
        created = NOW - timedelta(days=(i % 20), hours=i)
        finished = created + timedelta(minutes=5) if state in ("succeeded", "failed", "cancelled") else None
        cur.execute(
            "INSERT INTO workflow_run VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)",
            (uid(f"{biz}-run-{i}"), t, b, f"របាយការណ៍ប្រចាំខែ #{i}", state, created, finished,
             "VALIDATION_FAILED" if state == "failed" else None,
             '{"ai_text": "SECRET-AI-NARRATIVE-DO-NOT-LEAK"}'),
        )
    for i, status in enumerate(["active", "active", "draft", "pending_approval", "suspended"]):
        cur.execute("INSERT INTO agent_version VALUES (%s,%s,%s,%s,%s)",
                    (uid(f"{biz}-agent-{i}"), t, b, f"Agent {i}", status))
    approvers = [p for p, ms in PRINCIPALS.items() for (bb, r) in ms if bb == biz and r == "approver"]
    for i in range(scale * 6):
        approver = uid(approvers[i % len(approvers)]) if approvers else None
        expires = NOW + timedelta(hours=6 if i % 3 == 0 else 72)
        status = "pending" if i % 4 != 3 else "approved"
        cur.execute("INSERT INTO approval_request VALUES (%s,%s,%s,%s,%s,%s,%s,%s,%s)",
                    (uid(f"{biz}-appr-{i}"), t, b, "publish_report", ["low", "medium", "high"][i % 3],
                     status, approver, expires, '{"body": "SECRET-PAYLOAD"}'))
    for i, status in enumerate(["in_review", "in_review", "approved", "draft"]):
        approved_at = NOW - timedelta(days=1) if status == "approved" else None
        cur.execute("INSERT INTO report_run VALUES (%s,%s,%s,%s,%s,%s,%s)",
                    (uid(f"{biz}-report-{i}"), t, b, f"របាយការណ៍ {i}", status, NOW - timedelta(days=i), approved_at))
    for i, kind in enumerate(["missing", "missing", "invalid", "duplicate"]):
        cur.execute("INSERT INTO data_finding VALUES (%s,%s,%s,%s,%s,%s)",
                    (uid(f"{biz}-finding-{i}"), t, b, uid(f"{biz}-import-{i % 2}"), kind, "open"))
    for i in range(scale * 12):
        cur.execute("INSERT INTO audit_event VALUES (%s,%s,%s,%s,%s,%s,%s)",
                    (uid(f"{biz}-audit-{i}"), t, b, NOW - timedelta(minutes=i * 7),
                     f"principal:{i % 3}", "report.view", "success"))


def main(dsn: str, scale: int = 1) -> None:
    with psycopg.connect(dsn) as conn, conn.cursor() as cur:
        for name, label in TENANTS.items():
            cur.execute("INSERT INTO tenant VALUES (%s,%s)", (uid(name), label))
        for name, (tenant, label) in BUSINESSES.items():
            cur.execute("INSERT INTO business VALUES (%s,%s,%s)", (uid(name), uid(tenant), label))
        for role, perms in ROLE_PERMISSIONS.items():
            for p in perms:
                cur.execute("INSERT INTO role_permission VALUES (%s,%s)", (role, p))
        for name, memberships in PRINCIPALS.items():
            cur.execute("INSERT INTO principal VALUES (%s,%s)", (uid(name), name))
            cur.execute("INSERT INTO proto_session VALUES (%s,%s,%s)",
                        (token_hash(f"dev-{name}"), uid(name), NOW + timedelta(days=30)))
            for biz, role in memberships:
                cur.execute("INSERT INTO membership VALUES (%s,%s,%s,%s)",
                            (uid(BUSINESSES[biz][0]), uid(biz), uid(name), role))
        cur.execute("INSERT INTO principal VALUES (%s,%s)", (uid("expired"), "expired"))
        cur.execute("INSERT INTO proto_session VALUES (%s,%s,%s)",
                    (token_hash("dev-expired"), uid("expired"), NOW - timedelta(days=1)))
        for biz in BUSINESSES:
            seed_business(cur, biz, scale)


if __name__ == "__main__":
    main(sys.argv[1], int(sys.argv[2]) if len(sys.argv) > 2 else 1)
