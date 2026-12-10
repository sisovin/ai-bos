# AI-BOS Backend

This directory is reserved for the AI-BOS API, authorization, agent orchestration, workflow runtime, integrations, data processing, reporting, and background workers.

> **Current status:** Planning only. No backend source code, dependency manifest, database migration, test suite, or runnable service exists yet. M0 has not received final approval, so this directory does not authorize implementation or deployment.

For the product-level overview and current gate status, see the [root README](../README.md).

## Responsibilities

The backend will own all authoritative decisions and state, including:

- Authentication and trusted principal resolution.
- Tenant and business membership enforcement.
- Role- and permission-based authorization.
- Business, agent, tool, provider, workflow, and approval configuration.
- Versioned agent definitions and capability-scoped delegation.
- Durable workflow and task state.
- Exact-action human approval binding.
- Secure provider and tool execution.
- Data ingestion, validation, provenance, and deterministic KPI calculation.
- Khmer report assembly and source-lineage tracking.
- Usage/cost controls and audit events.
- Permission-scoped knowledge retrieval, when approved for implementation.

## Proposed Runtime

| Area | Planned baseline |
|---|---|
| API | Python with FastAPI |
| Primary database | PostgreSQL |
| Database authorization | Application checks with PostgreSQL RLS as defense-in-depth |
| Cache/coordination | Redis |
| Background execution | Dedicated worker process |
| Workflow state | Durable engine or database-backed state machine; decision pending |
| Knowledge retrieval | PostgreSQL + pgvector, pending benchmark |
| File storage | S3-compatible object storage |
| AI integration | Provider-independent adapters for OpenAI, Anthropic, and Google |
| Local runtime | Docker Compose |

These are proposed choices from the M0 design, not installed or approved infrastructure.

## Planned Module Boundaries

```text
app/
├── api/                  # Versioned HTTP routes and dependency wiring
├── auth/                 # Principal, session, membership, and authorization
├── tenants/              # Tenant, business, department, and membership models
├── agents/               # Agent definitions, versions, hierarchy, and capabilities
├── workflows/            # Workflow/task definitions, runs, state, and recovery
├── approvals/            # Exact-action approval requests and decisions
├── tools/                # Tool registry, gateway, and connector policies
├── providers/            # LLM provider adapters and routing policy
├── knowledge/            # Ingestion, versioning, ACLs, retrieval, and memory policy
├── data/                 # Imports, validation, source records, and findings
├── reporting/            # KPI calculation, report runs, and artifacts
├── usage/                # Budget, metering, and usage records
├── audit/                # Protected security and business audit events
├── common/               # Shared typed contracts and framework-independent helpers
└── workers/              # Durable background workflow consumers
```

This layout is a planning contract. It must be reconciled with approved ADRs before scaffolding.

## Core Invariants

Implementation must preserve these non-negotiable rules:

1. **Server-derived context:** Tenant and business scope comes from trusted membership data, never from an unverified client header or request body.
2. **Authorization everywhere:** Protected APIs, services, workers, tools, files, cache, retrieval, and database access independently enforce scope.
3. **Deny by default:** Unknown permissions, tools, providers, or policies do not execute.
4. **Permission ceilings:** Delegated agents cannot exceed the effective permissions of the delegating principal or agent.
5. **Untrusted model output:** Model responses and generated tool arguments require schema validation and independent authorization.
6. **Exact-action approval:** Approval binds the actor, tenant, business, target, action, canonical payload digest, policy version, and expiry.
7. **Approval invalidation:** A relevant payload, destination, policy, or authorization change requires a new approval.
8. **Durable execution:** Persisted state must survive worker restarts without duplicate external side effects.
9. **Deterministic facts:** Authoritative KPI values and validations use versioned, testable code, not LLM arithmetic.
10. **Source lineage:** Imports and report values retain source, version/hash, calculation, validation, and review references.
11. **No silent invention:** Missing or invalid data remains explicitly missing unless a human-approved rule defines another result.
12. **Separate knowledge and records:** Agent memory and retrieved text do not become authoritative business records.

## API Contract

The proposed API contract must:

- Use versioned JSON endpoints and typed request/response schemas.
- Authenticate before resolving tenant and business scope.
- Return stable, non-sensitive error codes.
- Never expose stack traces, secrets, provider prompts, or internal policy details.
- Validate file type, decoded content, size, and schema before ingestion.
- Apply idempotency to commands that may be retried.
- Emit a correlation ID for requests, tasks, provider calls, and tool calls.
- Return pagination and filtering behavior that cannot bypass authorization.
- Redact secrets and sensitive business content from access logs.

The frontend must not be trusted to hide forbidden operations; access is enforced by the backend at execution time.

## Workflow Model

Planned workflow states:

```text
queued
running
waiting_for_approval
needs_review
succeeded
failed
cancelled
```

Every state transition should record the workflow/task identity, actor or execution identity, verified scope, policy version, timestamp, outcome, and correlation data.

Before a sensitive external side effect:

1. Revalidate current identity and membership.
2. Re-evaluate provider/tool policy and budget.
3. Verify approval identity, payload digest, destination, policy version, and expiry.
4. Claim the operation atomically with an idempotency key.
5. Record the outcome or an explicit uncertain-outcome state.
6. Prevent an unsafe blind replay.

## Tenant and Data Isolation

Every tenant-owned record must carry `tenant_id`; business-owned records must also carry `business_id`.

Isolation must be verified across:

- API queries and mutations.
- PostgreSQL rows, constraints, and RLS policies.
- Connection-pool session context.
- Redis keys and pub/sub channels.
- Object-storage keys and signed URLs.
- Vector/index metadata and retrieval results.
- Workflow and worker payloads.
- Logs, traces, metrics, exports, and backups.

PostgreSQL RLS is intended as defense-in-depth, not a replacement for service authorization. Pool handling must prove that transaction-scoped identity cannot leak to another request.

## Monthly Reporting Flow

The first reference workflow is Healthcare and NGO monthly operational reporting:

1. A user selects an authorized business, period, and source.
2. The API records a durable run and immutable source manifest.
3. An authorized collector imports or reads source records.
4. Validation identifies missing, duplicate, invalid, or inconsistent data.
5. Versioned deterministic code calculates KPIs.
6. An analyst component drafts findings with source references.
7. A reporting component drafts Khmer output.
8. QA reconciles calculations, claims, source coverage, and missing values.
9. A human approves, rejects, or requests revision.
10. The approved artifact, approver, version, and audit record are retained.

Use synthetic or properly de-identified data until privacy and security review permits otherwise.

## Security Requirements

The initial implementation must not expose:

- Credentials, provider keys, private keys, or session tokens.
- Raw sensitive prompts in application logs.
- Client-supplied tenant scope as trusted identity.
- Provider calls that bypass allowlist, classification, budget, and egress policy.
- RAG content that fails ACL checks.
- High-risk side effects without valid approval.
- Modified or deleted audit records to ordinary application roles.

Required security review areas are documented in the [Threat Model](../docs/governance/m0/rc2/docs/05-THREAT-MODEL.md).

## Testing Requirements

Before enabling a milestone, retain evidence for the relevant:

- Unit tests with deterministic fixtures.
- API contract and migration tests.
- Cross-tenant and cross-business authorization negative tests.
- Database RLS and connection-pool contamination tests.
- Worker restart, duplicate-delivery, and uncertain-outcome tests.
- Approval expiry, mutation, revocation, and authorization tests.
- Provider allowlist, fallback, budget, and redaction tests.
- Tool argument validation and permission-ceiling tests.
- File parser, malformed-upload, size, and resource-boundary tests.
- RAG ACL, revoked-access, and prompt-injection tests.
- Golden-data KPI accuracy and source-lineage tests.
- Audit integrity and secret/log scanning.

Each result must record requirement ID, commit/build, environment, command, expected result, actual result, status, artifact reference, reviewer, and date. See the [Acceptance Criteria](../docs/governance/m0/rc2/docs/06-ACCEPTANCE-CRITERIA.md).

## Configuration and Secrets

Future setup must provide a reviewed `.env.example` without real secrets. Expected configuration categories include:

- API and worker host settings.
- Database and Redis connection configuration.
- Object-storage endpoint and bucket/prefix configuration.
- Identity/session settings.
- Secret-manager references.
- Approved AI provider/model policy.
- Budget and rate limits.
- Observability endpoints.
- Localization timezone.

Do not commit plaintext credentials, connection strings containing passwords, private keys, session secrets, provider keys, or production data.

## Local Development

No setup or run command is published yet because no approved backend implementation exists. This section must be completed later with verified:

1. Supported Python version and package manager.
2. Dependency installation and lockfile procedure.
3. Local infrastructure startup.
4. Migration and rollback commands.
5. API and worker startup commands.
6. Lint, formatting, type-check, and test commands.
7. Seed policy using synthetic/de-identified data only.
8. Troubleshooting and health-check procedures.

## Definition of Done

A backend change is not complete until:

- It is traceable to an approved requirement or authorized remediation item.
- Protected operations include server-side authorization tests.
- Database changes have tested forward and rollback migrations.
- Retry and idempotency behavior is defined for side effects.
- Logs and error responses do not leak secrets or sensitive content.
- Focused tests pass with retained evidence.
- Open decisions, limitations, and migration/rollback notes are documented.
- Required security, domain, QA, and human reviews are recorded.

## Governance References

- [Software Requirements Specification](../docs/governance/m0/rc2/docs/02-SRS.md)
- [System Architecture](../docs/governance/m0/rc2/docs/03-SYSTEM-ARCHITECTURE.md)
- [Architecture Decisions](../docs/governance/m0/rc2/docs/04-ADR.md)
- [Threat Model](../docs/governance/m0/rc2/docs/05-THREAT-MODEL.md)
- [Acceptance Criteria](../docs/governance/m0/rc2/docs/06-ACCEPTANCE-CRITERIA.md)
- [Issue Register](../docs/governance/m0/rc2/docs/09-ISSUE-REGISTER.csv)
- [Review Action Gate](../docs/governance/m0/rc2/docs/17-REVIEW-ACTION-GATE.md)
