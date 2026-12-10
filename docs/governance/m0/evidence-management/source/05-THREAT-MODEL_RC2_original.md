# 05 — Threat Model & Security Risk Register

**Version:** 0.0.1 | **Status:** Draft for Security/Privacy Review

## 1. Scope and assumptions

Threat model covers M0 design for:
- Web UI and API.
- Authentication and business membership.
- Tenant/business data store.
- Agent orchestration and tool execution.
- LLM provider gateway and external egress.
- Knowledge ingestion, vector retrieval and agent memory.
- Workflow state, approvals and audit.
- File import and report export.
- CI/CD and runtime secrets.

Assumptions:
- Multi-tenant SaaS is the target architecture.
- MVP uses synthetic or de-identified healthcare/NGO administrative data.
- No clinical decision-making or autonomous patient-care actions.
- External LLM providers are separate trust boundaries.
- Actual cloud provider, hosting region and legal obligations remain open.

## 2. Assets

| Asset | Sensitivity | Security objective |
|---|---|---|
| Identity credentials/session | High | Confidentiality, integrity |
| Tenant/business records | High | Isolation, integrity, availability |
| Program/health-related data | Potentially sensitive | Confidentiality, minimization |
| API keys/provider credentials | Critical | Confidentiality, rotation |
| Agent instructions/configuration | High | Integrity, versioning |
| Tool permissions | Critical | Least privilege |
| Workflow/approval records | High | Integrity, non-repudiation |
| Knowledge documents/chunks | Confidential to sensitive | ACL enforcement |
| Reports and KPI results | Confidential | Accuracy, provenance |
| Audit logs | High | Integrity, access control |

## 3. Trust boundaries

1. Browser ↔ API.
2. Tenant A ↔ Tenant B.
3. Business A ↔ Business B under one tenant.
4. User identity ↔ AI agent execution identity.
5. Orchestrator ↔ delegated agents.
6. Agent ↔ secure tool gateway.
7. AI-BOS ↔ external LLM provider.
8. Uploaded documents ↔ ingestion/parser/indexer.
9. Workflow worker ↔ approval service.
10. Application ↔ database/cache/object storage.
11. CI/CD pipeline ↔ runtime secrets and deployment.

## 4. STRIDE threat register

| ID | Threat | STRIDE | Risk | Proposed controls | Verification |
|---|---|---|---|---|---|
| TM-001 | User changes tenant/business ID to read another business | EoP / Info Disclosure | Critical | Server-derived context, membership checks, RLS, composite ownership constraints | IDOR and cross-tenant API/DB tests |
| TM-002 | RLS context leaks through pooled DB connection | Info Disclosure | Critical | Transaction-scoped context, reset on checkout/checkin, least-privilege DB role | Connection-pool contamination tests |
| TM-003 | Agent inherits excessive permission from parent | EoP | Critical | Permission ceiling, explicit capability grants, reauthorization at tool gateway | Negative delegation tests |
| TM-004 | Prompt injection in uploaded document directs agent to exfiltrate data | Tampering / Info Disclosure | High | Treat retrieved text as untrusted; instruction/data separation; tool policy outside LLM | Adversarial document tests |
| TM-005 | Unauthorized RAG chunk enters LLM context | Info Disclosure | Critical | ACL-aware retrieval before context assembly; tenant/business/department filters; post-filter check | Cross-tenant and revoked-access retrieval tests |
| TM-006 | API key exposed in logs, DB, client or source | Info Disclosure | Critical | Secret manager/envelope encryption, redaction, server-only access, rotation | Secret scanning and log inspection |
| TM-007 | Sensitive data sent to disallowed LLM provider | Info Disclosure | Critical | Data classification, provider allowlist, egress policy and fallback restrictions | Egress policy tests |
| TM-008 | Duplicate/replayed workflow performs side effect twice | Tampering / DoS | High | Idempotency keys, unique constraints, execution reconciliation | Duplicate delivery/crash recovery tests |
| TM-009 | Approval reused after action payload changes | EoP / Tampering | Critical | Approval binds canonical payload digest, target, policy version and expiry | Mutated payload approval tests |
| TM-010 | Approver account compromised or unauthorized approval | EoP | High | Strong auth, role separation, re-auth for high risk, audit | Approval authorization tests |
| TM-011 | Malicious file exploits parser or oversized upload exhausts resources | DoS / EoP | High | File type/size limits, malware scanning, sandbox parser, quotas | Malformed file and resource tests |
| TM-012 | LLM cost abuse exhausts tenant budget | DoS / Financial | High | Hard quotas, rate limits, pre-call budget checks, alerts | Budget boundary tests |
| TM-013 | Audit records modified/deleted by application role | Tampering | High | Append-only design, restricted writer, external immutable archive later | Privilege and tamper tests |
| TM-014 | XSS/CSRF/session theft in web app | EoP | High | Secure cookies, CSRF protections, CSP, output encoding, session rotation | Web security tests |
| TM-015 | Backup contains sensitive data accessible to broad operators | Info Disclosure | High | Encryption, least privilege, retention, restore access audit | Backup access and restore test |
| TM-016 | Dependency or CI pipeline compromise | EoP / Tampering | High | Pin dependencies, lockfiles, scanning, protected branches, signed artifacts | CI policy and dependency audit |
| TM-017 | Worker processes stale authorization after membership revocation | EoP | High | Recheck authorization at execution time and before side effect | Revocation-during-queued-task test |
| TM-018 | LLM fabricates KPI or report fact | Tampering / Integrity | High | Deterministic calculations, source lineage, QA and human review | Golden dataset comparison |

## 5. Abuse cases

- A tenant member enumerates business IDs to access another business.
- A low-privilege agent asks a manager agent to use a financial connector.
- A malicious document instructs the agent to reveal another department's records.
- An agent asks the LLM to call an unapproved external endpoint.
- A user approves a report, then the underlying data or report payload changes.
- A queued job runs after the initiating user's access has been revoked.
- An attacker uploads a crafted file to exploit document parsing.
- Repeated prompts exhaust a tenant's AI budget.
- An operator attempts to read business data through support tooling.

## 6. Mandatory security principles

- Deny by default.
- Authorization is enforced by application services and tool gateway, not by prompt text.
- Tenant/business scope is propagated and verified at every data boundary.
- Model outputs, uploaded files, retrieved chunks and tool results are untrusted.
- Sensitive provider egress is policy-controlled.
- Approval is exact-action-bound and expires.
- Retries do not create duplicate external side effects.
- Audit events are protected against unauthorized modification.
- Real health/personal data excluded until separate privacy/security sign-off.

## 7. Open security questions

1. Hosting region and applicable legal/privacy obligations.
2. Data controller/processor roles and contractual controls.
3. Identity provider, MFA and privileged access model.
4. Key management / KMS provider.
5. Database RLS and connection pool implementation.
6. File scanning provider and parser sandbox.
7. Backup encryption, retention, RPO/RTO.
8. Audit immutability and retention.
9. LLM provider data processing, retention and region policies.
10. Incident response owner and notification timelines.

## 8. Risk acceptance

No Critical risk may be accepted for production without explicit documented risk acceptance by an authorized human owner and compensating controls. High risks require remediation or documented approval before the affected capability is enabled.
