# 16 — M1–M10 Evidence & Acceptance Gate Matrix

**Status:** DRAFT. Each milestone must produce a more detailed test plan before implementation.

| Milestone | Evidence required | Gate owner role | Gate condition |
|---|---|---|---|
| M1 — Multi-Tenant | migrations, auth tests, API/DB/worker cross-tenant negative tests | Security + QA + Product Owner | No cross-tenant bypass; approved role matrix |
| M2 — Business Builder | onboarding/agent proposal tests, activation approval tests, Khmer UAT | Product + Frontend QA | Config activation human-approved |
| M3 — Multi-LLM Gateway | adapter contract tests, provider egress, budget/fallback tests | AI Lead + Security | No disallowed provider or data transfer |
| M4 — Multi-Agent | agent registry tests, hierarchical permission tests, task lineage logs | Agent Engineer + Security | Unauthorized delegation blocked |
| M5 — Workflow & Governance | crash/restart tests, exact-action approval, idempotency and uncertain-outcome reconciliation | Workflow + Security + QA | No unapproved high-risk side effect |
| M6 — Knowledge/RAG | ACL retrieval, index/version, revocation and leakage tests | Knowledge + Security | Unauthorized chunks never reach model context |
| M7 — NGO Reporting Pilot | golden dataset, KPI calculations, provenance, discrepancy, reviewer signoff | Domain/M&E + QA | 100% golden fixture numerical accuracy and missing-state correctness |
| M8 — Command Center | role-scoped UI/E2E, Khmer UX review, data source reconciliation | UX + Product + Security | Dashboard doesn't mix fact/estimate/AI inference |
| M9 — Billing/BYOK | secret lifecycle tests, usage reconciliation, billing/webhook integrity | Finance + Security + QA | No leakage, cost accounting reconciled |
| M10 — Production | security audit, load tests, backup restore, monitoring, incident plan, release signoff | Operations + Security + Owner | Full production readiness gate approved |

## Not a roadmap claim

The 3-month MVP may implement selected portions of M0–M8, not complete M0–M10. Billing and full production deployment remain deferred. This matrix identifies evidence required at later gates; no tests were executed by generating this document.
