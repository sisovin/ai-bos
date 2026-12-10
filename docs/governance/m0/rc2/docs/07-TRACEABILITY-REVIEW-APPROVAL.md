# 07 — Requirements Traceability, Open Decisions & Approval

**Version:** 0.0.1 | **Status:** Draft for Review

## 1. Traceability matrix

| Requirement group | PRD IDs | SRS area | Architecture section | Threat IDs | Acceptance |
|---|---|---|---|---|---|
| Khmer localization | FR-001 | NFR-010 | Presentation layer / ADR-007 | TM-014 | M0-AC-011, MVP-AC-019 |
| Identity & tenant isolation | FR-002–005 | 3.1, 7 | Tenant model / ADR-002 | TM-001, TM-002, TM-014, TM-017 | M0-AC-006, MVP-AC-002 |
| Business Builder | FR-006–008 | API/config versioning | Application layer | TM-003, TM-010 | MVP-AC-003 |
| Agent system | FR-009–010 | 3.2 | Agent orchestration / ADR-003 | TM-003, TM-004 | MVP-AC-004–005 |
| LLM gateway | FR-011–012 | 3.2, 7 | Multi-LLM gateway / ADR-004 | TM-006, TM-007, TM-012 | MVP-AC-006–007 |
| Workflow & approval | FR-013–015 | 3.3 | Workflow runtime / ADR-005 | TM-008–010, TM-017 | MVP-AC-008–011, 017 |
| Data & reporting | FR-016–020 | 3.4 | Reporting flow / ADR-008 | TM-011, TM-018 | MVP-AC-012–016 |
| Dashboard & audit | FR-021–022 | NFR-007, 013 | Presentation/application | TM-013 | MVP-AC-018, 020 |
| RAG & knowledge | FR-023 | 3.4, 7 | Knowledge/RAG / ADR-006 | TM-004, TM-005 | M0-AC-006, MVP-AC-015 |
| Usage/cost | FR-024 | NFR-014 | LLM gateway / billing module | TM-012 | Future M9 criteria |
| Export | FR-025 | Interface requirements | Reporting module | TM-011 | Future report export tests |

## 2. Open decision register

| ID | Decision needed | Owner role | Blocking? |
|---|---|---|---|
| OD-001 | Confirm tenant/business/branch/department hierarchy | Product Owner + Architect | Yes |
| OD-002 | Confirm pilot data dictionary, KPI formulas and reporting template | Domain Owner / M&E | Yes for pilot |
| OD-003 | Approve user roles and permission matrix | Product Owner + Security | Yes |
| OD-004 | Select authentication/OIDC approach | Architect + Security | Yes for M1 |
| OD-005 | Select durable workflow engine after comparison/prototype | Architect | Yes before M5 |
| OD-006 | Select secret/KMS mechanism and BYOK lifecycle | Security/DevOps | Yes before provider credentials |
| OD-007 | Confirm approved LLM providers, data processing terms and region policy | Product Owner + Security | Yes before live data egress |
| OD-008 | Confirm hosting region and privacy/legal requirements | Owner + Privacy reviewer | Yes before sensitive data |
| OD-009 | Confirm storage, backup retention, RPO/RTO | DevOps + Owner | Yes before production |
| OD-010 | Confirm KPI performance/load targets after hardware baseline | Architect + QA | No for M0; before M10 |
| OD-011 | Confirm Khmer date/number display conventions | Product Owner + Khmer reviewer | Yes for localization sign-off |
| OD-012 | Name accountable reviewers and approval authority | Project Owner | Yes for M0 closure |

## 3. Review workflow

1. Product review: scope, personas, user journeys, business value.
2. Domain review: data dictionary, KPI definitions, report workflow.
3. Architecture review: component boundaries, ADRs, data model and technology choices.
4. Security/privacy review: threat model, access control, data classification, provider egress.
5. Khmer localization review: terminology, UI labels, date/number formatting.
6. Consolidation: resolve comments and update document versions.
7. Final approval: authorized owner records GO / CONDITIONAL GO / NO-GO.

## 4. Approval register

| Artifact | Reviewer role | Reviewer name | Decision | Date | Comments |
|---|---|---|---|---|---|
| PRD | Product Owner | Pending | Pending | — | — |
| SRS | Product Owner + Architect | Pending | Pending | — | — |
| Architecture | Principal Architect | Pending | Pending | — | — |
| ADR set | Principal Architect + Owner | Pending | Pending | — | — |
| Threat Model | Security/Privacy Reviewer | Pending | Pending | — | — |
| Pilot workflow/KPI | Healthcare & NGO Domain Owner | Pending | Pending | — | — |
| Khmer localization | Khmer Language Reviewer | Pending | Pending | — | — |
| M0 milestone | Project Owner | Pending | Pending | — | — |

## 5. M0 decision record

- **Decision:** Pending.
- **GO:** all mandatory M0 acceptance criteria passed and blockers closed.
- **CONDITIONAL GO:** only non-critical open items remain, each with owner, due date and accepted risk; no unresolved critical security/privacy issue.
- **NO-GO:** missing core scope, architecture, security controls, or approval authority; or unresolved critical risk.
