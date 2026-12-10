# 03 — System Architecture & Design

**Version:** 0.0.1 | **Status:** Draft for Review

## 1. Architectural principles

1. Khmer-first, multilingual-ready.
2. Tenant and business isolation from inception.
3. Modular monolith first; extract services only when justified by measured needs.
4. Human-directed and risk-based autonomy.
5. Least privilege; deny by default.
6. Provider-independent LLM abstraction.
7. Durable workflow state and auditable execution.
8. Deterministic code for calculations and business rules.
9. Source-of-truth records remain in authoritative business data stores.
10. Evidence before architecture change.

## 2. Context diagram

```mermaid
flowchart LR
    U["ម្ចាស់អាជីវកម្ម / អ្នកប្រើប្រាស់"]
    UI["Next.js Khmer UI"]
    API["FastAPI Application"]
    ID["Identity & Authorization"]
    ORCH["Lead Orchestrator"]
    WF["Workflow / Task Runtime"]
    TG["Secure Tool Gateway"]
    LLM["Multi-LLM Gateway"]
    KB["Knowledge & RAG"]
    DB[("PostgreSQL")]
    REDIS[("Redis")]
    OBJ[("Object Storage")]
    P1["OpenAI"]
    P2["Claude"]
    P3["Gemini"]

    U --> UI --> API
    API --> ID
    ID --> ORCH
    ORCH --> WF
    WF --> TG
    WF --> LLM
    WF --> KB
    API --> DB
    WF --> DB
    WF --> REDIS
    KB --> DB
    KB --> OBJ
    LLM --> P1
    LLM --> P2
    LLM --> P3
```

## 3. Logical components

### 3.1 Presentation layer
- Khmer-first Next.js web app.
- Business onboarding, agent builder, workflow console, approvals, reports and dashboard.
- i18n framework with Khmer default and English-ready message catalogs.

### 3.2 API and application layer
- FastAPI modular application.
- Modules: identity, tenants, businesses, memberships, agents, workflows, approvals, integrations, knowledge, reporting, usage and audit.
- API contracts versioned and validated.

### 3.3 Identity and authorization
- Resolve principal, tenant, business, roles and policy.
- Enforce authorization on API, worker, tool and retrieval operations.
- No implicit trust of model-generated identity or client-provided tenant ID.

### 3.4 Agent orchestration
- Lead Orchestrator plans/delegates.
- Agent registry holds versioned definitions.
- Delegation is constrained by explicit capability and permission grants.
- Agents are not privileged users; each execution has a service identity and scoped authorization context.

### 3.5 Workflow runtime
- Persist workflow/task state.
- Support queued, running, waiting_for_approval, succeeded, failed, cancelled and needs_review states.
- Idempotency keys and deduplication for side effects.
- Durable engine choice remains open pending ADR review.

### 3.6 Multi-LLM gateway
- Provider adapters for OpenAI, Anthropic and Google.
- Policy router checks provider allowlist, data classification, model capability, region/retention constraints, budget and task policy.
- Fallback only to pre-approved providers with compatible data policy.
- No provider key or raw sensitive prompt in logs.

### 3.7 Knowledge and memory
- Document ingestion, versioning, chunking and indexing.
- Retrieval must enforce tenant/business/department/document ACL before content reaches an LLM.
- Memory is separate from authoritative business records and has retention/deletion controls.
- Retrieved documents and tool output are untrusted content.

### 3.8 Reporting and analytics
- Data ingestion and validation.
- Deterministic calculation service for KPIs.
- Report composition service.
- Narrative generation is clearly labelled; every number has source lineage.

## 4. Tenant and business isolation model

Proposed logical hierarchy:

`Platform → Tenant (customer account) → Business → Branch/Department → Users/Agents/Resources`

- Every tenant-owned record includes `tenant_id`.
- Business-owned records also include `business_id`.
- Application authorization checks membership and permission.
- PostgreSQL Row-Level Security (RLS) is proposed as defense-in-depth, not the only control.
- RLS session context must be transaction-scoped and safe under connection pooling.
- Redis keys, object storage prefixes, vector metadata and workflow payloads must carry verified tenant/business scope.
- Background workers revalidate membership, policy and resource ownership at execution time.
- Cross-tenant support/admin access is disabled by default and requires explicit, audited break-glass policy if later introduced.

## 5. Approval binding

Approval record should include:
- approval_id
- tenant_id and business_id
- requested_by principal / agent execution ID
- action_type and target resource
- canonicalized action parameters or payload digest
- policy version
- risk classification
- approver identity and decision
- decision timestamp and expiry
- execution attempt ID and final outcome

If payload, destination, policy or relevant authorization changes, approval must be invalidated and requested again.

## 6. Data flow — monthly reporting

1. Human selects business, reporting period and authorized source.
2. API authenticates and resolves tenant/business membership.
3. Workflow creates a durable run and immutable source manifest.
4. Data Collector reads approved sources.
5. Validator checks schema, duplicates, missing values and business rules.
6. Deterministic calculation engine computes KPI values.
7. Analyst agent drafts findings with source references.
8. Reporting agent creates Khmer draft.
9. QA service checks numeric reconciliation and evidence coverage.
10. Human reviewer approves, rejects or requests revision.
11. Approved report is versioned and stored; audit event records approval and publication.

## 7. Deployment view

MVP:
- Docker Compose local/test environment.
- Web container, API container, worker container, PostgreSQL, Redis.
- Object storage may be local S3-compatible emulator for development.
- Secrets supplied through secure environment/secret mechanism; never committed.
- CI runs lint, type checks, migrations, unit/integration tests and security scans.

Production topology, cloud provider, region, high availability, backup RPO/RTO and network segmentation remain M10 decisions.

## 8. Architecture constraints and non-goals

- Do not split into microservices solely for fashion.
- Do not treat Redis as authoritative data storage.
- Do not let LLM calculate authoritative KPI values.
- Do not treat prompt instructions as authorization.
- Do not let agents inherit unrestricted permissions.
- Do not send sensitive data to unapproved providers.
- Do not enable identifiable health data in pilot before formal approval.
