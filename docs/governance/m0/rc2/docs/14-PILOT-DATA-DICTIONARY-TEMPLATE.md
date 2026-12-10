# 14 — Healthcare & NGO Reporting Specification (Domain Review Template)

**Status:** TEMPLATE / OPEN — must be completed and signed by Data/M&E owner.

## 1. Indicator dictionary template

| Indicator ID | Khmer label | English label | Source file/tab/column | Reporting period | Eligibility | Numerator | Denominator | Aggregation | Units | Missing rule | Zero rule | Validation | Owner | Approval |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| EXAMPLE-01 | សកម្មភាពបានអនុវត្ត | Activities completed | `synthetic_activities.csv/status` | YYYY-MM | Approved planned activities | Count status=completed | Count planned | COUNT | activities | NOT_REPORTED separate | 0 allowed | source reconciliation | Pending | PENDING |
| TBD | TBD | TBD | TBD | TBD | TBD | TBD | TBD | TBD | TBD | TBD | TBD | TBD | Pending | PENDING |

**Important:** Example row is illustrative only and must not be treated as an approved UNICEF/RACHA indicator definition.

## 2. Synthetic test fixture requirements

Create at least two fixtures with independently known expected results:
- Fixture A: Complete and internally consistent inputs.
- Fixture B: Missing, duplicate, malformed date/number, disputable source values, and clear zero vs not-reported distinctions.

Each fixture must include source manifest, schema version, file hash, expected calculations, source lineage and negative tests.

## 3. Reporting template (proposed)

1. Report metadata: tenant/business, program, reporting period, version, author/reviewer.
2. Executive summary — label generated analytical commentary separately.
3. Activities implementation: planned/actual, variance and evidence links.
4. KPI table with numerator, denominator, unit, calculation formula and source.
5. Missing/disputed/not-reported section.
6. Risks and corrective actions (proposals, not automatic directives).
7. QA findings and limitations.
8. Human approval record and artifact digest.

## 4. Domain acceptance

The domain reviewer must confirm that all real pilot indicator calculations and eligibility rules come from an authoritative source and not from AI assumptions. Never silently replace missing data with zero. No real patient-identifiable records in initial pilot.

**Reviewer:** __________________ **Decision:** Pending **Date:** __________
