# 06 — Acceptance Criteria & Definition of Done

**Version:** 0.0.1 | **Status:** Draft for Review

## A. M0 milestone acceptance

| ID | Acceptance criterion | Evidence required |
|---|---|---|
| M0-AC-001 | PRD defines product vision, personas, goals, scope and non-goals | Reviewed PRD |
| M0-AC-002 | PRD defines reference business and monthly reporting pilot | Approved workflow and scope |
| M0-AC-003 | SRS defines functional and non-functional requirements with IDs | Reviewed SRS |
| M0-AC-004 | Requirements are testable and measurable or marked as open decision | Requirements review record |
| M0-AC-005 | Architecture documents components, trust boundaries and data flows | Architecture review |
| M0-AC-006 | Tenant/business isolation design covers DB, cache, object, vector, workers and logs | Security architecture review |
| M0-AC-007 | ADRs record context, alternatives, trade-offs, decision status and rollback | ADR review/sign-off |
| M0-AC-008 | Threat model includes assets, trust boundaries, STRIDE, abuse cases and mitigations | Security review |
| M0-AC-009 | Critical/high risks have verification controls and owners or remain explicit blockers | Risk register |
| M0-AC-010 | Acceptance criteria cover M1–M10 traceably | Traceability matrix |
| M0-AC-011 | Khmer-first localization requirements are defined and reviewable | Localization checklist |
| M0-AC-012 | Data privacy and synthetic/de-identified pilot constraints are documented | Privacy review |
| M0-AC-013 | Open decisions and assumptions are explicitly recorded | Open decision register |
| M0-AC-014 | Product Owner reviews and approves PRD/SRS/scope | Signed approval record |
| M0-AC-015 | Principal Architect reviews and approves architecture/ADRs | Signed approval record |
| M0-AC-016 | Security/Privacy reviewer approves threat model or records blocking findings | Signed review record |
| M0-AC-017 | Data/M&E domain reviewer validates pilot workflow and KPI source requirements | Signed review record |
| M0-AC-018 | Khmer reviewer validates core terminology and localization requirements | Signed review record |
| M0-AC-019 | All blocking issues are closed or formally accepted with owner and due date | Issue register |
| M0-AC-020 | M0 exit decision is recorded as GO / CONDITIONAL GO / NO-GO | Milestone decision record |

**M0 is not Passed until M0-AC-001–020 have evidence and required human approvals.** A draft package alone does not satisfy approval criteria.

## B. MVP end-to-end acceptance (later M7/M8 gates)

| ID | Acceptance criterion | Evidence required |
|---|---|---|
| MVP-AC-001 | Owner can create a business workspace | E2E test |
| MVP-AC-002 | Tenant A cannot read or mutate Tenant B data | Negative security tests |
| MVP-AC-003 | Business description produces editable draft configuration | UI/API test |
| MVP-AC-004 | Agent definitions are versioned and permission-scoped | DB/API tests |
| MVP-AC-005 | Delegated agent cannot exceed permission ceiling | Negative tool tests |
| MVP-AC-006 | At least one approved LLM provider works through gateway | Provider integration test |
| MVP-AC-007 | Disallowed provider fallback is blocked | Egress policy test |
| MVP-AC-008 | Workflow state survives worker restart | Recovery test |
| MVP-AC-009 | Duplicate delivery does not duplicate side effect | Idempotency test |
| MVP-AC-010 | Approval is bound to exact action and invalidated by payload mutation | Approval security test |
| MVP-AC-011 | Revoked user/agent access is rechecked before execution | Revocation test |
| MVP-AC-012 | Data import records provenance and validation findings | Import test |
| MVP-AC-013 | Missing data is surfaced, not invented | Golden dataset test |
| MVP-AC-014 | KPI calculations match independently computed expected values | Calculation test |
| MVP-AC-015 | RAG never places unauthorized chunks in model context | Retrieval security test |
| MVP-AC-016 | Report claims and numbers have source lineage or are labelled inference | QA review |
| MVP-AC-017 | Human can approve/reject/request revision | UAT |
| MVP-AC-018 | Dashboard respects business permissions | Role-based UAT |
| MVP-AC-019 | Khmer P0 screens render correctly on desktop/mobile | Localization UAT |
| MVP-AC-020 | Audit records identify actor, tenant, business, action, time and outcome | Audit test |

## C. Definition of Done for each milestone
- Scope and acceptance criteria agreed before implementation.
- Code/configuration changes linked to requirement IDs.
- Migrations reviewed and tested.
- Automated tests executed; command and results retained.
- Security/authorization tests included for protected operations.
- Logs contain no secrets or unnecessary sensitive data.
- Known limitations and open risks disclosed.
- Reviewer evidence attached.
- Human approval recorded where required.

## D. Evidence format

Each test result must record:
- Test ID and requirement ID.
- Repository commit SHA / build version.
- Environment and dependencies.
- Exact command or test procedure.
- Expected result.
- Actual result.
- Pass/fail/block status.
- Logs/artifact reference.
- Reviewer and date.

Do not mark a criterion Passed because a file exists or an AI agent says it passed.
