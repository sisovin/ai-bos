# 02 — Software Requirements Specification (SRS)

**Version:** 0.0.1 | **Status:** Draft for Review

## 1. Purpose

កំណត់តម្រូវការបច្ចេកទេស និង quality attributes សម្រាប់ AI-BOS v1.0 MVP ដើម្បីឱ្យការរចនា ការអភិវឌ្ឍ និងការធ្វើតេស្តអាចវាស់វែងបាន។

## 2. System context

- Client: Next.js/React/TypeScript web application.
- API: Python/FastAPI.
- Primary system of record: PostgreSQL.
- Cache/coordination: Redis.
- Knowledge retrieval: PostgreSQL + pgvector (pending benchmark).
- File/object storage: S3-compatible (provider TBD).
- AI provider adapters: OpenAI, Anthropic, Google.
- Background execution: worker process + durable workflow mechanism (technology TBD).
- Local environment: Docker Compose.

## 3. Functional requirements

SRS adopts FR-001–FR-025 from the PRD. The following technical behavior is mandatory:

### 3.1 Identity and tenant context
- Every authenticated request must resolve an authenticated principal and active tenant/business context.
- Tenant/business context must be derived from trusted server-side membership/authorization, not blindly accepted from a client-supplied header or body.
- Each business-scoped query must enforce tenant and business ownership/permission.
- Background jobs must carry immutable tenant, business, actor, and execution context and revalidate current authorization before sensitive operations.

### 3.2 Agent execution
- Each agent definition must have a version, owner scope, role, instructions, allowed tools, data scopes, input/output schema, autonomy policy, and supervisor relationship.
- Delegated agents may not receive permissions beyond the delegating principal/agent's effective permission ceiling.
- Model output is untrusted input. Tool arguments must be schema-validated and independently authorized.
- Agent execution must be bounded by timeout, iteration/task budget, token/cost budget, and allowed tool list.

### 3.3 Workflow and approvals
- Workflow state transitions must be explicit and persisted.
- Retries must be limited to idempotent or safely deduplicated operations.
- Approval must bind to the exact action type, canonical parameters/payload digest, target, business, requesting identity, policy version, and expiry.
- Any material change to approved parameters invalidates the approval.
- A worker restart must not create duplicate side effects.
- Approval revocation, user deactivation, membership removal, or policy changes must be rechecked before execution.

### 3.4 Data and reporting
- Original source files/records must be preserved or referenced immutably according to retention policy.
- Import pipeline must record source identifier, file hash or source version, uploader, import timestamp, schema version and validation findings.
- Missing data must remain missing; system must not invent or silently impute values.
- KPI calculations must be deterministic, versioned and unit-tested.
- Every material number in a report must link to a calculation result and source lineage.
- LLM-generated narrative must be labelled as generated analysis and must not override source values.

## 4. Non-functional requirements

| ID | Quality attribute | Requirement / verification |
|---|---|---|
| NFR-001 | Security | Server-side authorization on every protected API and tool operation; negative tests required |
| NFR-002 | Tenant isolation | Tenant/business scoping across DB, cache, object store, vector retrieval, logs and workers |
| NFR-003 | Privacy | Use synthetic/de-identified data until approved privacy controls permit sensitive data |
| NFR-004 | Availability | MVP test environment recovery behavior documented; production SLA not set in M0 |
| NFR-005 | Reliability | Workflow state durable across worker restart; retry behavior tested |
| NFR-006 | Integrity | Transactional constraints and deterministic KPI calculations |
| NFR-007 | Auditability | Security-relevant actions produce tamper-resistant or append-only audit records; implementation design to be validated |
| NFR-008 | Performance | Establish baseline under declared test hardware; set p95 targets after baseline, not by guess |
| NFR-009 | Scalability | Modular boundaries support later worker/service scaling; no unsupported concurrency claims |
| NFR-010 | Localization | P0 UI, validation, notifications and reports Khmer-first; Unicode normalization and font rendering tested |
| NFR-011 | Accessibility | Keyboard navigation, readable contrast, labels and responsive layouts tested for P0 flows |
| NFR-012 | Maintainability | Typed API contracts, migrations, automated tests, ADRs and reproducible local setup |
| NFR-013 | Observability | Structured logs, metrics, traces and correlation IDs; redact secrets and sensitive content |
| NFR-014 | Cost control | Per-tenant/business/task model usage and hard budget checks before provider calls where feasible |
| NFR-015 | Portability | Containerized local environment; provider-specific code isolated behind adapters |

## 5. Data requirements

### 5.1 Core entities (logical)
- Tenant
- Business
- Branch / Department
- User
- Membership
- Role / Permission
- AgentDefinition / AgentVersion
- AgentRelationship
- ToolConnection / SecretReference
- LLMProvider / ModelPolicy
- WorkflowDefinition / WorkflowRun / TaskRun
- ApprovalRequest / ApprovalDecision
- KnowledgeDocument / DocumentVersion / Chunk
- DataImport / SourceRecord / ValidationFinding
- KPI definition / KPI result
- ReportRun / ReportArtifact
- UsageEvent
- AuditEvent

### 5.2 Data classification
- Public
- Internal
- Confidential business data
- Sensitive personal data (restricted; excluded from initial pilot unless separately approved)

### 5.3 Retention
Retention/deletion periods are an open decision for M0. The system must not claim compliance with any legal regime until jurisdiction, controller/processor roles, data categories, and legal basis are reviewed.

## 6. Interface requirements
- Web UI in Khmer by default; language framework must support English later.
- API uses versioned JSON contracts.
- API errors must not expose stack traces, secrets or internal prompts.
- External providers accessed only through gateway.
- Tools accessed only through secure tool gateway.
- File uploads validate size, type, content and malware scanning policy before ingestion (exact limits pending).

## 7. Security requirements
- Passwords (if password auth is used) hashed using a modern password hashing scheme.
- Sessions/tokens protected; token lifecycle and revocation policy defined.
- Secrets encrypted with managed key/envelope approach; no plaintext secrets in DB, logs or source.
- Least privilege and deny-by-default.
- RAG retrieval applies tenant/business/department/document permissions before content is sent to LLM.
- Prompt injection and untrusted document instructions cannot override platform policy.
- Egress/provider policy evaluated before sending data externally.
- Admin/support access is explicit, time-bound where appropriate, and audited.
- Backup access is restricted and restoration tested before production.

## 8. Test requirements
- Unit, integration, API contract, authorization negative, tenant-isolation, workflow recovery, RAG access-control, provider adapter, deterministic calculation, localization, accessibility and end-to-end tests.
- Test results must include commit/version, environment, command, outcome, timestamp and known exclusions.
- No milestone may be marked Passed from code inspection alone when runtime tests are required.

## 9. Open technical decisions
- Auth/OIDC provider and session architecture.
- RLS implementation details and connection-pool safety.
- Durable workflow engine selection.
- Object storage provider and malware scanning.
- Vector indexing strategy and permission-filter enforcement.
- Key management provider and BYOK encryption/rotation.
- Logging/metrics/tracing stack.
- File limits, backup RPO/RTO and retention.
- Performance targets after baseline measurement.
