# SE-04 — AI Provider Data Egress & Privacy Policy

**Status: DRAFT — NO LIVE SENSITIVE EGRESS AUTHORIZED**  
**Source finding:** SE-04 | **Severity:** BLOCKER | **Owner role:** Privacy Reviewer + Project Owner

## Policy baseline (proposed)
Until privacy/procurement/legal review is approved, **permit only synthetic test data** for external provider integration and block identifiable patient data, employee PII, donor-confidential records and secrets from AI provider egress. De-identification must be documented and assessed for re-identification risk; do not assume renaming columns is enough.

## Policy design questions
1. Data categories: Public / Internal / Confidential / Restricted, including examples.
2. Provider allowlist and approved models by classification/task.
3. Provider contractual terms, location/region, retention, training usage, subprocessors and deletion rights verified from provider's current documents.
4. What data may enter prompts, embeddings, logs, traces and reports?
5. Fallback restrictions: provider switches require same-or-stricter approved policy; fail closed on unknown status.
6. Credential ownership, encryption, rotation, incident actions and audit logs.
7. Explicit decision: allowed egress, blocked egress, residual risk, approver and review date.

## Draft matrix (human review required)
| Data class | Example | External LLM egress | Decision owner |
|---|---|---|---|
| Synthetic | Generated sample records with no real identifiers | Conditional after test account and provider approval | Privacy/Owner |
| Public | Published public procedures | Proposal: permitted on approved provider | Privacy/Owner |
| Internal | Internal work plans | Pending review / deny default | Privacy/Owner |
| Confidential | Donor/NGO unpublished datasets | DENY pending explicit terms and scope | Privacy/Owner |
| Restricted | Identifiable medical/personal information, secrets | DENY for initial MVP | Privacy/Owner |

## Evidence Checklist
- [ ] EV-SE-04-01 Approved data classification and provider-by-class allowlist.
- [ ] EV-SE-04-02 Current provider terms, region/retention/data-processing evidence with access dates.
- [ ] EV-SE-04-03 Egress control design (pre-send checks, provider fallback, secrets, audit/monitoring).
- [ ] EV-SE-04-04 Privacy and Project Owner review decisions.

## Closure test
Approved policy names provider(s), allowed data classes, region/retention and fail-closed behavior. No sensitive egress may proceed without explicit approval. A documented design review alone does not prove technical enforcement; M3 integration tests will verify it.

**Closure:** OPEN | **Reviewer:** __________ | **Decision:** PENDING | **Date:** __________
