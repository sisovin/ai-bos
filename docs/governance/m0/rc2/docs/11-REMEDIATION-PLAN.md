# 11 — M0 Correction Plan and Re-review Checklist

**Status:** Proposed actions; not a completed remediation report.

## 1. Priority 0 — Must resolve before formal M0 GO

| Priority | Findings | Required action | Human accountable role | Evidence for closure |
|---|---|---|---|---|
| P0 | PM-02 | Name five reviewer groups, decision authority and conflict rules | Project Owner | Named sign-off records |
| P0 | AR-01 | Approve canonical tenant/business hierarchy and cross-tenant membership logic | Owner + Architect | Signed architecture diagram/data model |
| P0 | SE-01 | Assign risk owners and document treatment of critical risks | Security Lead | Reviewed risk register |
| P0 | SE-04 | Set provider/region/privacy/retention policy; ban sensitive egress until approved | Privacy Lead + Owner | Approved data policy |
| P0 | DO-01 | Approve reporting data dictionary and KPI formulas | Domain/M&E Lead | Signed indicator catalog |
| P0 | KH-01 | Review Khmer UI terminology glossary and sample copy | Khmer Reviewer | Approved glossary |

## 2. Priority 1 — Design clarifications / explicit dated deferrals

| Priority | Findings | Required action | Gate |
|---|---|---|---|
| P1 | PM-01, PM-03, PM-04, PM-05 | Clarify P0/P1, rebaseline timeline, resource estimate, gate mapping | M0 / M1 |
| P1 | AR-02, AR-03, AR-04, AR-05 | Logical ERD, workflow-engine evaluation, interface contract, model policy | M0 / before related implementation |
| P1 | SE-02, SE-03, SE-05 | RLS/worker plan, crash-safe approvals, audit/secret controls | M0 / M1 / M5 |
| P1 | DO-02, DO-03, DO-04, DO-05 | Golden datasets, missingness, report format, PII scan policy | M0 / before pilot |
| P1 | KH-02, KH-03, KH-04, KH-05 | Unicode, date policy, device/accessibility and export test cases | Before UI/UAT |

## 3. Proposed sequence

1. Hold human product review and assign accountable decision makers.
2. Hold architect + security workshop on tenant hierarchy, RLS and approval states.
3. Hold domain/M&E session to approve data dictionary, indicators and sample report.
4. Hold Khmer language/UX review with glossary and sample strings.
5. Update draft documents and issue register; close findings only with referenced evidence.
6. Perform independent technical consistency review after revisions.
7. Record real sign-off and final project owner decision.
8. Publish `M0 v0.0.2 Final Approved Baseline` **only if** the gate is GO (or documented CONDITIONAL GO with permitted scope).

## 4. Current completion state

- Desk review: **Completed**.
- Issue identification: **Completed, findings open**.
- Proposed design amendments: **Drafted**.
- Human reviews and approval: **Not performed in this session**.
- M0 final approved baseline: **Not issued**.
