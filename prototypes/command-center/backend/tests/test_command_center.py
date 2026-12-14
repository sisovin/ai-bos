"""Tests mapped to the design's test plan (T-numbers). Synthetic data only."""
import json
import logging

import psycopg
import pytest

from app import sections
from tests.conftest import auth, cc, uid

ALL = ["workflows", "agents", "approvals", "reports", "data_findings", "audit", "usage"]

# Proposed role x section matrix (design section 5). ok / not_permitted / disabled
MATRIX = {
    "owner-a":    dict(workflows="ok", agents="ok", approvals="ok", reports="ok", data_findings="ok", audit="ok", usage="disabled"),
    "approver-a": dict(workflows="ok", agents="not_permitted", approvals="ok", reports="ok", data_findings="not_permitted", audit="not_permitted", usage="not_permitted"),
    "analyst-a":  dict(workflows="ok", agents="not_permitted", approvals="not_permitted", reports="ok", data_findings="ok", audit="not_permitted", usage="not_permitted"),
    "auditor-a":  dict(workflows="ok", agents="ok", approvals="not_permitted", reports="ok", data_findings="ok", audit="ok", usage="not_permitted"),
}


# ---------- MVP-AC-018: permissions ----------

@pytest.mark.parametrize("principal", list(MATRIX))
def test_T1_role_section_matrix(client, principal):
    r = cc(client, "biz-a1", principal)
    assert r.status_code == 200, r.text
    got = {k: v["status"] for k, v in r.json()["sections"].items()}
    assert got == MATRIX[principal]


def test_T3_not_permitted_carries_no_data(client):
    body = cc(client, "biz-a1", "analyst-a").json()
    for name, sec in body["sections"].items():
        if sec["status"] != "ok":
            assert set(sec) <= {"status", "error_code"}, name


def test_T4_approver_counts_only_visible_approvals(client, db_urls):
    owner = cc(client, "biz-a1", "owner-a").json()["sections"]["approvals"]["data"]
    appr = cc(client, "biz-a1", "approver-a").json()["sections"]["approvals"]["data"]
    with psycopg.connect(db_urls["super"]) as c:
        expected = c.execute(
            "SELECT count(*) FROM approval_request WHERE business_id=%s AND status='pending' "
            "AND expires_at > now() AND approver_principal_id=%s", (uid("biz-a1"), uid("approver-a"))).fetchone()[0]
    assert appr["pending_total"] == expected == appr["awaiting_me"]
    assert owner["pending_total"] > appr["pending_total"]
    assert owner["awaiting_me"] == 0


# ---------- NFR-001: server-side authorization (negative) ----------

def test_T6_no_session(client):
    r = cc(client, "biz-a1", None)
    assert r.status_code == 401 and r.json()["error"]["code"] == "AUTH_REQUIRED"


@pytest.mark.parametrize("header", ["Bearer nope", "Bearer dev-expired", "Basic abc", "Bearer "])
def test_T6_invalid_or_expired_session(client, header):
    r = client.get(f"/v1/businesses/{uid('biz-a1')}/command-center", headers={"Authorization": header})
    assert r.status_code == 401


def test_T7_member_without_dashboard_view(client):
    r = cc(client, "biz-a1", "member-a")
    assert r.status_code == 403 and r.json()["error"]["code"] == "PERMISSION_DENIED"


def test_T8_other_tenant_business_looks_nonexistent(client):
    cross = cc(client, "biz-b1", "owner-a")
    missing = client.get("/v1/businesses/00000000-0000-4000-8000-000000000000/command-center", headers=auth("owner-a"))
    assert cross.status_code == missing.status_code == 404
    strip = lambda j: {"code": j["error"]["code"], "keys": sorted(j["error"])}
    assert strip(cross.json()) == strip(missing.json())


def test_T9_client_supplied_tenant_is_ignored(client):
    r = client.get(f"/v1/businesses/{uid('biz-a1')}/command-center",
                   headers={**auth("owner-a"), "X-Tenant-Id": uid("tenant-b")},
                   params={"tenant_id": uid("tenant-b")})
    assert r.status_code == 200
    assert uid("tenant-b") not in r.text and uid("biz-b1") not in r.text


def test_T11_removed_member_gets_404(client, db_urls):
    with psycopg.connect(db_urls["owner"], autocommit=True) as c:
        c.execute("DELETE FROM membership WHERE principal_id=%s AND business_id=%s", (uid("auditor-a"), uid("biz-a1")))
    try:
        assert cc(client, "biz-a1", "auditor-a").status_code == 404
    finally:
        with psycopg.connect(db_urls["owner"], autocommit=True) as c:
            c.execute("INSERT INTO membership VALUES (%s,%s,%s,'auditor')", (uid("tenant-a"), uid("biz-a1"), uid("auditor-a")))


# ---------- NFR-002: tenant and business isolation ----------

def _other_ids(db_urls, biz):
    with psycopg.connect(db_urls["super"]) as c:
        rows = []
        for t in ("workflow_run", "approval_request", "report_run", "audit_event", "agent_version"):
            rows += [str(r[0]) for r in c.execute(f"SELECT id FROM {t} WHERE business_id <> %s", (uid(biz),))]
        return rows


def test_T13_T14_no_foreign_ids_in_payload(client, db_urls):
    body = cc(client, "biz-a1", "owner-a").text
    leaked = [i for i in _other_ids(db_urls, "biz-a1") if i in body]
    assert leaked == []
    assert "SECRET" not in body  # T24 too: payload columns never selected


def test_T13_counts_match_own_business_only(client, db_urls):
    wf = cc(client, "biz-a1", "owner-a").json()["sections"]["agents"]["data"]["counts"]
    with psycopg.connect(db_urls["super"]) as c:
        n = c.execute("SELECT count(*) FROM agent_version WHERE business_id=%s", (uid("biz-a1"),)).fetchone()[0]
    assert sum(wf.values()) == n


def test_T15_rls_alone_blocks_cross_tenant_rows(db_urls):
    """Remove the app predicate: query as aibos_app with context for biz-a1, no WHERE clause."""
    with psycopg.connect(db_urls["app"]) as c:
        c.execute("SELECT set_config('app.tenant_id', %s, true), set_config('app.business_id', %s, true)",
                  (uid("tenant-a"), uid("biz-a1")))
        for t in ("workflow_run", "approval_request", "report_run", "audit_event", "agent_version", "data_finding"):
            others = c.execute(f"SELECT count(*) FROM {t} WHERE business_id <> %s", (uid("biz-a1"),)).fetchone()[0]
            assert others == 0, t


def test_T16_no_context_means_no_rows(db_urls):
    with psycopg.connect(db_urls["app"]) as c:
        for t in ("workflow_run", "approval_request", "audit_event"):
            assert c.execute(f"SELECT count(*) FROM {t}").fetchone()[0] == 0


def test_T16_guard_refuses_to_render_without_context(client, monkeypatch):
    """If context were lost mid-request, the section must be unavailable, never ok-with-zeros."""
    def lose_context(cur, s, ctx):
        cur.execute("SELECT set_config('app.business_id', '', true)")
        from app.scope import assert_context
        assert_context(cur, s)
    monkeypatch.setitem(sections.SECTIONS, "agents", ("agents.view", lose_context, None))
    sec = cc(client, "biz-a1", "owner-a").json()["sections"]["agents"]
    assert sec == {"status": "unavailable", "error_code": "SECTION_ERROR"}


def test_T17_pool_does_not_leak_context(client, pool):
    for _ in range(3):
        assert cc(client, "biz-a1", "owner-a").status_code == 200
        assert cc(client, "biz-a2", "owner-a2").status_code == 200
        assert cc(client, "biz-b1", "nobody").status_code == 401  # error path
    with pool.connection() as c:
        row = c.execute("SELECT app_tenant(), app_business(), app_principal()").fetchone()
        assert row == (None, None, None)
        assert c.execute("SELECT count(*) FROM workflow_run").fetchone()[0] == 0


def test_T19_logs_hold_no_business_content(client, caplog):
    caplog.set_level(logging.INFO, logger="command_center")
    cc(client, "biz-a1", "owner-a")
    rec = [r for r in caplog.records if r.getMessage() == "request"][-1]
    dumped = json.dumps({k: str(v) for k, v in rec.__dict__.items()}, ensure_ascii=False)
    assert "របាយការណ៍" not in dumped and "SECRET" not in dumped and "dev-owner-a" not in dumped
    assert rec.status_code == 200 and rec.correlation_id and "sections" in rec.__dict__


# ---------- Correctness and partial failure ----------

def test_T20_one_section_timeout_others_ok(client, settings, monkeypatch):
    def slow(cur, s, ctx):
        cur.execute("SELECT pg_sleep(5)")
    monkeypatch.setitem(sections.SECTIONS, "reports", ("reports.view", slow, None))
    r = cc(client, "biz-a1", "owner-a")
    assert r.status_code == 200
    secs = r.json()["sections"]
    assert secs["reports"] == {"status": "unavailable", "error_code": "SECTION_TIMEOUT"}
    assert secs["workflows"]["status"] == "ok" and secs["audit"]["status"] == "ok"


def test_T20_deadline_marks_remaining_sections(client, settings, monkeypatch):
    object.__setattr__(settings, "request_deadline_ms", 300)
    def slow(cur, s, ctx):
        cur.execute("SELECT pg_sleep(1)")
    monkeypatch.setitem(sections.SECTIONS, "workflows", ("workflows.view", slow, None))
    secs = cc(client, "biz-a1", "owner-a").json()["sections"]
    assert secs["workflows"]["status"] == "unavailable"
    assert secs["audit"] == {"status": "unavailable", "error_code": "SECTION_DEADLINE_EXCEEDED"}


def test_T21_database_down_is_503(settings):
    from fastapi.testclient import TestClient
    from psycopg_pool import ConnectionPool
    from app.main import create_app
    dead = ConnectionPool("postgresql://aibos_app:x@127.0.0.1:1/none", min_size=0, max_size=1, open=True,
                          kwargs={"autocommit": True, "connect_timeout": 1})
    c = TestClient(create_app(settings, dead), raise_server_exceptions=False)
    r = cc(c, "biz-a1", "owner-a")
    assert r.status_code == 503 and r.json()["error"]["code"] == "SERVICE_UNAVAILABLE"
    assert r.headers.get("Retry-After") and r.json()["error"]["correlation_id"]
    dead.close()


def test_T22_counts_consistent_within_snapshot(client, db_urls, monkeypatch):
    """A concurrent commit between two sections must not change what the later section sees."""
    original = sections.SECTIONS["agents"]
    def agents_then_write(cur, s, ctx):
        data = original[1](cur, s, ctx)
        with psycopg.connect(db_urls["owner"], autocommit=True) as w:
            w.execute("INSERT INTO audit_event VALUES (gen_random_uuid(), %s, %s, now(), 'concurrent', 'x', 'success')",
                      (uid("tenant-a"), uid("biz-a1")))
        return data
    monkeypatch.setitem(sections.SECTIONS, "agents", ("agents.view", agents_then_write, None))
    body = cc(client, "biz-a1", "owner-a").json()
    assert all(e["actor_ref"] != "concurrent" for e in body["sections"]["audit"]["data"]["events"])


def test_T23_list_cap_and_truncated(client):
    audit = cc(client, "biz-a1", "owner-a").json()["sections"]["audit"]["data"]
    assert len(audit["events"]) == 10 and audit["truncated"] is True


def test_T26_decision_reflected_without_cache(client, db_urls):
    before = cc(client, "biz-a1", "approver-a").json()["sections"]["approvals"]["data"]["awaiting_me"]
    with psycopg.connect(db_urls["owner"], autocommit=True) as c:
        rid = c.execute("SELECT id FROM approval_request WHERE approver_principal_id=%s AND status='pending' "
                        "AND expires_at > now() LIMIT 1", (uid("approver-a"),)).fetchone()[0]
        c.execute("UPDATE approval_request SET status='approved' WHERE id=%s", (rid,))
    try:
        after = cc(client, "biz-a1", "approver-a").json()["sections"]["approvals"]["data"]["awaiting_me"]
        assert after == before - 1
    finally:
        with psycopg.connect(db_urls["owner"], autocommit=True) as c:
            c.execute("UPDATE approval_request SET status='pending' WHERE id=%s", (rid,))


# ---------- Contract ----------

@pytest.mark.parametrize("params", [{"window_days": 0}, {"window_days": 31}, {"window_days": "x"},
                                    {"sections": "workflows,bogus"}, {"sections": ","}])
def test_invalid_parameters(client, params):
    r = cc(client, "biz-a1", "owner-a", **params)
    assert r.status_code == 422 and r.json()["error"]["code"] == "INVALID_PARAMETER"


def test_invalid_business_id(client):
    r = client.get("/v1/businesses/not-a-uuid/command-center", headers=auth("owner-a"))
    assert r.status_code == 422


def test_sections_filter_and_headers(client):
    r = cc(client, "biz-a1", "owner-a", sections="workflows,audit")
    assert r.status_code == 200 and set(r.json()["sections"]) == {"workflows", "audit"}
    assert r.headers["Cache-Control"] == "no-store" and r.headers["X-Correlation-Id"]
    assert r.json()["sections"]["workflows"]["links"] == {"list": "workflows.list"}


def test_correlation_id_echoed_when_valid(client):
    r = client.get(f"/v1/businesses/{uid('biz-a1')}/command-center",
                   headers={**auth("owner-a"), "X-Correlation-Id": "abc12345-test"})
    assert r.headers["X-Correlation-Id"] == "abc12345-test" == r.json()["correlation_id"]
    r2 = client.get(f"/v1/businesses/{uid('biz-a1')}/command-center",
                    headers={**auth("owner-a"), "X-Correlation-Id": "<script>"})
    assert r2.headers["X-Correlation-Id"] != "<script>"


def test_window_bounds_terminal_counts(client, db_urls):
    w1 = cc(client, "biz-a1", "owner-a", window_days=1).json()["sections"]["workflows"]["data"]["counts"]
    w30 = cc(client, "biz-a1", "owner-a", window_days=30).json()["sections"]["workflows"]["data"]["counts"]
    assert w1["succeeded"] <= w30["succeeded"]
    assert w1["queued"] == w30["queued"]  # active states are not windowed


def test_metrics_have_no_tenant_labels(client):
    cc(client, "biz-a1", "owner-a")
    text = client.get("/metrics").text
    assert "command_center_section_status_total" in text
    assert uid("tenant-a") not in text and uid("biz-a1") not in text


def test_app_role_cannot_bypass_rls(db_urls):
    with psycopg.connect(db_urls["super"]) as c:
        row = c.execute("SELECT rolsuper, rolbypassrls FROM pg_roles WHERE rolname='aibos_app'").fetchone()
        assert row == (False, False)
        owners = {r[0] for r in c.execute(
            "SELECT tableowner FROM pg_tables WHERE schemaname='public'")}
        assert owners == {"aibos_owner"}
        rls = dict(c.execute("SELECT relname, relrowsecurity FROM pg_class WHERE relname = ANY(%s)",
                             (["workflow_run", "agent_version", "approval_request", "report_run",
                               "data_finding", "audit_event", "membership"],)).fetchall())
        assert all(rls.values()) and len(rls) == 7
