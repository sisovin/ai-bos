-- PROTOTYPE ONLY (M0-CGO-001, WP-PROTO-CC-001). Synthetic data. Not an M1 schema.
-- Placeholder tenant -> business model; does NOT decide AR-01.
-- Run as the schema owner role (aibos_owner). The API connects as aibos_app,
-- which is not the owner and has no BYPASSRLS, so RLS applies to it.

CREATE TABLE tenant (
  id uuid PRIMARY KEY,
  name text NOT NULL
);

CREATE TABLE business (
  id uuid PRIMARY KEY,
  tenant_id uuid NOT NULL REFERENCES tenant(id),
  name text NOT NULL,
  UNIQUE (tenant_id, id)
);

CREATE TABLE principal (
  id uuid PRIMARY KEY,
  display_name text NOT NULL
);

-- Prototype fake session store. Real session design is pending.
CREATE TABLE proto_session (
  token_sha256 text PRIMARY KEY,
  principal_id uuid NOT NULL REFERENCES principal(id),
  expires_at timestamptz NOT NULL
);

-- Placeholder role catalogue (proposed matrix, pending owner).
CREATE TABLE role_permission (
  role text NOT NULL,
  permission text NOT NULL,
  PRIMARY KEY (role, permission)
);

CREATE TABLE membership (
  tenant_id uuid NOT NULL,
  business_id uuid NOT NULL,
  principal_id uuid NOT NULL REFERENCES principal(id),
  role text NOT NULL,
  PRIMARY KEY (business_id, principal_id),
  FOREIGN KEY (tenant_id, business_id) REFERENCES business(tenant_id, id)
);

CREATE TABLE workflow_run (
  id uuid PRIMARY KEY,
  tenant_id uuid NOT NULL,
  business_id uuid NOT NULL,
  workflow_name text NOT NULL CHECK (char_length(workflow_name) <= 120),
  state text NOT NULL CHECK (state IN ('queued','running','waiting_for_approval','needs_review','succeeded','failed','cancelled')),
  created_at timestamptz NOT NULL,
  finished_at timestamptz,
  error_code text,
  payload jsonb, -- may hold AI text; must never be returned by the dashboard
  FOREIGN KEY (tenant_id, business_id) REFERENCES business(tenant_id, id),
  CHECK ((state IN ('succeeded','failed','cancelled')) = (finished_at IS NOT NULL))
);
CREATE INDEX workflow_run_state_idx ON workflow_run (tenant_id, business_id, state, created_at DESC);
CREATE INDEX workflow_run_failed_idx ON workflow_run (tenant_id, business_id, finished_at DESC) WHERE state = 'failed';

CREATE TABLE agent_version (
  id uuid PRIMARY KEY,
  tenant_id uuid NOT NULL,
  business_id uuid NOT NULL,
  agent_name text NOT NULL,
  status text NOT NULL CHECK (status IN ('draft','pending_approval','active','suspended','retired')),
  FOREIGN KEY (tenant_id, business_id) REFERENCES business(tenant_id, id)
);
CREATE INDEX agent_version_status_idx ON agent_version (tenant_id, business_id, status);

CREATE TABLE approval_request (
  id uuid PRIMARY KEY,
  tenant_id uuid NOT NULL,
  business_id uuid NOT NULL,
  action_type text NOT NULL,
  risk text NOT NULL CHECK (risk IN ('low','medium','high','critical')),
  status text NOT NULL CHECK (status IN ('pending','approved','rejected','expired','invalidated')),
  approver_principal_id uuid REFERENCES principal(id),
  expires_at timestamptz NOT NULL,
  payload jsonb, -- never returned by the dashboard
  FOREIGN KEY (tenant_id, business_id) REFERENCES business(tenant_id, id)
);
CREATE INDEX approval_pending_idx ON approval_request (tenant_id, business_id, expires_at) WHERE status = 'pending';
CREATE INDEX approval_pending_approver_idx ON approval_request (tenant_id, business_id, approver_principal_id) WHERE status = 'pending';

CREATE TABLE report_run (
  id uuid PRIMARY KEY,
  tenant_id uuid NOT NULL,
  business_id uuid NOT NULL,
  title text NOT NULL,
  status text NOT NULL CHECK (status IN ('draft','in_review','approved','rejected','revision_requested')),
  updated_at timestamptz NOT NULL,
  approved_at timestamptz,
  FOREIGN KEY (tenant_id, business_id) REFERENCES business(tenant_id, id)
);
CREATE INDEX report_run_status_idx ON report_run (tenant_id, business_id, status, updated_at DESC);

CREATE TABLE data_finding (
  id uuid PRIMARY KEY,
  tenant_id uuid NOT NULL,
  business_id uuid NOT NULL,
  import_id uuid NOT NULL,
  kind text NOT NULL CHECK (kind IN ('missing','invalid','duplicate','inconsistent')),
  status text NOT NULL CHECK (status IN ('open','resolved','accepted')),
  FOREIGN KEY (tenant_id, business_id) REFERENCES business(tenant_id, id)
);
CREATE INDEX data_finding_open_idx ON data_finding (tenant_id, business_id, kind) WHERE status = 'open';

CREATE TABLE audit_event (
  id uuid PRIMARY KEY,
  tenant_id uuid NOT NULL,
  business_id uuid NOT NULL,
  occurred_at timestamptz NOT NULL,
  actor_ref text NOT NULL,
  action text NOT NULL,
  outcome text NOT NULL CHECK (outcome IN ('success','denied','failed')),
  FOREIGN KEY (tenant_id, business_id) REFERENCES business(tenant_id, id)
);
CREATE INDEX audit_event_recent_idx ON audit_event (tenant_id, business_id, occurred_at DESC);

-- ---------- Row-level security (defense in depth, ADR-002) ----------
-- Context is set per transaction with set_config(..., true) (SET LOCAL semantics).
-- RLS is not FORCEd: the owner role (migrations, seed) bypasses it; the API role
-- aibos_app is not the owner and has NOBYPASSRLS, so it is always subject to it.
-- tests/test_command_center.py::test_app_role_cannot_bypass_rls checks this.
CREATE FUNCTION app_tenant() RETURNS uuid LANGUAGE sql STABLE AS
  $$ SELECT nullif(current_setting('app.tenant_id', true), '')::uuid $$;
CREATE FUNCTION app_business() RETURNS uuid LANGUAGE sql STABLE AS
  $$ SELECT nullif(current_setting('app.business_id', true), '')::uuid $$;
CREATE FUNCTION app_principal() RETURNS uuid LANGUAGE sql STABLE AS
  $$ SELECT nullif(current_setting('app.principal_id', true), '')::uuid $$;

ALTER TABLE membership ENABLE ROW LEVEL SECURITY;
CREATE POLICY membership_self ON membership FOR SELECT
  USING (principal_id = app_principal());

DO $$
DECLARE t text;
BEGIN
  FOREACH t IN ARRAY ARRAY['workflow_run','agent_version','approval_request','report_run','data_finding','audit_event'] LOOP
    EXECUTE format('ALTER TABLE %I ENABLE ROW LEVEL SECURITY', t);
    EXECUTE format(
      'CREATE POLICY %I ON %I FOR SELECT USING (tenant_id = app_tenant() AND business_id = app_business())',
      t || '_scope', t);
  END LOOP;
END $$;

-- ---------- Application role grants (read-only prototype) ----------
GRANT SELECT ON proto_session, role_permission, membership,
  workflow_run, agent_version, approval_request, report_run, data_finding, audit_event
  TO aibos_app;
GRANT EXECUTE ON FUNCTION app_tenant(), app_business(), app_principal() TO aibos_app;
