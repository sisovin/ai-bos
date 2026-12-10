# 13 — Design Reconciliation & Open Decisions (Proposed)

**Date:** ១០ ធ្នូ ២០២៦ | **Status:** Proposed technical resolutions; NOT APPROVED.

## A. Scope reconciliation (PM-01)

**Conflict:** PRD FR-023 treats permission-scoped RAG as P1 optional, while MVP-AC-015 seems mandatory.  
**Proposed correction:** For the three-month core MVP, permission-scoped RAG is *feature-flagged P1*. If disabled, MVP-AC-015 = `NOT APPLICABLE (feature disabled)` and is not counted as Passed. If enabled in M6/M7, authorization and retrieval negative tests are **mandatory** before any real knowledge data may be used.  
**Decision owner:** Product Owner + Security Reviewer.  
**No-go:** RAG feature must not be activated before its own security tests pass.

## B. Proposed canonical organization hierarchy (AR-01)

```text
Platform
  └── Tenant (contract/account/legal customer entity)
       └── Business (independent business workspace)
            └── Branch (optional)
                 └── Department (optional)
```

Users are global principals with **tenant membership**; each membership may carry **business grants** and role scopes. A user belonging to Business A does not thereby access Business B, even within the same tenant. Cross-business access requires explicit grant with reason, expiry where relevant, scope and audit.

A tenant owner is not implicitly authorized to exfiltrate sensitive business data through agent/provider/tool actions; explicit policies still apply. Platform operators have no ambient data access. **This is a candidate decision requiring Product/Security approval.**

## C. Draft logical data model and isolation invariants (AR-02)

| Entity | Required scope keys | Important constraints |
|---|---|---|
| tenant | id | Unique key; legal/billing owner decision pending |
| business | id, tenant_id | Unique (tenant_id,id); FK tenant |
| membership | principal_id, tenant_id, optional business_id | FK tenant/business; role grants separated from identity |
| department | id, tenant_id, business_id | Composite FK business; optional parent |
| agent_definition | id, tenant_id, business_id, version | Composite FK business; immutable published agent version |
| workflow_run | id, tenant_id, business_id, actor_id | Runtime authorization snapshot plus revalidation |
| approval_request | id, tenant_id, business_id, action_digest | Exact action binding; unique execution attempt |
| knowledge_document | id, tenant_id, business_id, acl_version | ACL + version + source lineage |
| kpi_result | id, tenant_id, business_id, calculation_version | Source manifest and deterministic formula |
| audit_event | id, tenant_id, business_id, actor_id | Protected append-only record/policy-controlled access |

**Isolation:** application authorization + scoped SQL + RLS defense-in-depth + scoped cache/object/vector/worker. Validate with cross-tenant and same-tenant-cross-business negative tests. DB table owners and bypass roles require special scrutiny. RLS transaction context must not leak through pooled connections.

## D. Draft typed agent/task/tool contracts (AR-04)

```json
{
  "tenant_id": "tenant-uuid",
  "business_id": "business-uuid",
  "workflow_run_id": "workflow-run-uuid",
  "task_id": "task-uuid",
  "agent_version_id": "agent-version-uuid",
  "requested_by": "principal-uuid",
  "operation": "report.validate",
  "input_schema_version": "1.0",
  "input_artifact_ids": ["source-artifact-uuid"],
  "permissions_snapshot_id": "policy-revision-id",
  "idempotency_key": "opaque-value",
  "correlation_id": "trace-uuid",
  "deadline_at": "ISO8601",
  "output_schema_version": "1.0"
}
```

All IDs shown are examples. On execution: recheck current authorization; validate JSON schemas; classify errors as retryable/transient vs permanent/security; do not retry non-idempotent side effects without reconciliation. Do not trust agent-generated tenant/context IDs.

## E. Durable workflow engine selection rubric (AR-03)

Compare (1) custom PostgreSQL-backed state machine, (2) mature durable workflow product, (3) managed orchestration. Evaluate: crash semantics, exact-once-effect strategy (not naïve exactly-once delivery), approval pause/resume, auditing, licensing, vendor lock-in, local Docker support, operational burden, latency and cost. **Do not lock an engine in M0 without evaluation.** Select before M5; create test fixture for worker kill/restart and retry/reconciliation.

## F. Exact-action approval and side-effect reconciliation (SE-03)

Candidate action lifecycle: `DRAFT → APPROVAL_PENDING → APPROVED → RESERVED → CONSUMED/UNCERTAIN → RECONCILED` with `REJECTED`, `EXPIRED`, `CANCELLED` alternatives. Define canonical payload encoding and hash, destination, business, actor, policy version, expiry, approval ID and attempt ID. `UNCERTAIN` outcome after crash/unknown provider status **must not be resent automatically**; require reconciliation or new explicit authorization. Atomic transitions and database constraints must be designed before M5 implementation. Approvals are invalid on payload, destination or security-policy changes.

## G. Data egress policy draft (SE-04)

| Data class | MVP external AI egress | Condition |
|---|---|---|
| Synthetic test data | Candidate ALLOW | Approved provider allowlist, logging redaction, budget and tenant policy |
| Public documents | Candidate ALLOW | Rights/source validation and provider policy |
| Confidential business data | DENY pending approval | Risk assessment, owner consent, provider processing/retention/region terms |
| Personal/health data | DENY by default | Separate lawful basis, DPIA/privacy review where applicable, approved provider + minimization |
| Credentials/secrets | DENY | Never send to LLM |

This is **not** a legal compliance certification. Provider-specific terms, hosting region and retention rules require explicit approval.

## H. Pilot missing-value semantics (DO-03)

| State | Meaning | KPI treatment |
|---|---|---|
| `MISSING` | Expected record/value absent | Exclude from validated denominator only if approved formula says so; flag |
| `ZERO_OBSERVED` | Observed numeric zero | Include as zero, with source |
| `NOT_REPORTED` | Reporting party did not report | Do not replace with zero |
| `NOT_APPLICABLE` | Not applicable by definition | Exclude only per indicator rule |
| `ESTIMATED` | Estimate with method/source | Report separately; prohibit silent mixing with observed |
| `DISPUTED` | Conflicting source/validation | Stop affected KPI or flag unresolved discrepancy |

## I. Remaining decisions that block M0 or dependent milestones

- Named owner/reviewers and signing authority (PM-02).
- Canonical hierarchy and matrix for user/agent/business grants (AR-01).
- Likelihood/impact, accountable risk owners and residual-risk signoff (SE-01).
- Provider contractual data retention/region/egress policy (SE-04).
- Domain-approved KPI formulas, source mapping, test fixtures and report template (DO-01).
- Khmer glossary and sample UI language approved by reviewer (KH-01).
- Rebaseline the 3-month plan using measured team capacity, budget and current progress (PM-03/PM-04).

## J. Normative / engineering references (not implementation evidence)

- NIST AI RMF Generative AI Profile (AI 600-1): https://www.nist.gov/publications/artificial-intelligence-risk-management-framework-generative-artificial-intelligence
- OWASP Agentic AI — Threats & Mitigations: https://genai.owasp.org/resource/agentic-ai-threats-and-mitigations/
- OWASP Top 10 for Agentic Applications (2026): https://genai.owasp.org/2025/12/09/owasp-genai-security-project-releases-top-10-risks-and-mitigations-for-agentic-ai-security/
- PostgreSQL Row Security Policies: https://www.postgresql.org/docs/current/ddl-rowsecurity.html

These references support review methods and security considerations; they do **not** establish that the AI-BOS implementation is secure or tested.
