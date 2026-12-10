# DO-01 — Healthcare & NGO Reporting Data Dictionary & KPI Catalog

**Status: DRAFT TEMPLATE — KPI FORMULAS NOT APPROVED**  
**Source finding:** DO-01 | **Severity:** BLOCKER | **Owner role:** Healthcare & NGO Domain/M&E Lead

## គោលបំណង
រៀបចំ data dictionary និង indicator definitions ដែលអាចត្រួតពិនិត្យឡើងវិញបាន មុនអនុញ្ញាតឱ្យ AI រកលំនាំ ឬបង្កើតប្រយោគសន្និដ្ឋាន។

## 1. Data dictionary template
| Field ID | Field Khmer | Source file/sheet/column | Type | Unit | Valid values/range | Missing handling | Owner | Approved? |
|---|---|---|---|---|---|---|---|---|
| DATA-001 | កាលបរិច្ឆេទសកម្មភាព | TBD | date | day | yyyy-mm-dd | Missing != zero | TBD | NO |
| DATA-002 | ឈ្មោះសកម្មភាព | TBD | text | — | Controlled vocabulary | Flag if missing | TBD | NO |
| DATA-003 | ចំនួនអ្នកចូលរួម | TBD | integer | persons | >=0 | Null vs 0 distinguished | TBD | NO |

**These are placeholder field examples, not an approved program dataset.**

## 2. KPI dictionary template
| Indicator ID | Official name | Numerator | Denominator | Aggregation | Period | Scope & eligibility | Data source/version | Exception policy | Expected fixture | Reviewed? |
|---|---|---|---|---|---|---|---|---|---|---|
| KPI-TBD | Pending M&E definition | TBD | TBD / N/A | TBD | Monthly | TBD | TBD | Pending | TBD | NO |

## 3. Data-quality semantics requiring approval
- `0` = observed valid zero.
- `MISSING` = no value provided.
- `NOT_REPORTED` = expected report not submitted.
- `NOT_APPLICABLE` = indicator not relevant.
- `ESTIMATED` = explicitly labelled estimate, not measured actual.
- Invalid text-formatted numeric fields must be parsed through documented rules (e.g., age stored as string), not silently discarded.
- Deduplication key and record-level exclusion policy require independent verification.
- Baseline and subsequent rounds must be distinguishable and maintain source lineage.
- Reference dataset and expected KPI outputs for two synthetic fixtures must be approved (DO-02 also).

## Evidence Checklist
- [ ] EV-DO-01-01 Complete field dictionary and source locations.
- [ ] EV-DO-01-02 Official KPI numerator/denominator/formulas and aggregation rules.
- [ ] EV-DO-01-03 Approved missing-value, duplicate and discrepancy escalation policy.
- [ ] EV-DO-01-04 Domain/M&E reviewer approval with version and hash.

## Closure test
Domain reviewer confirms every required KPI has source, formula, numerator/denominator where appropriate, period, unit, exception policy and responsible owner. Sample calculations and independent expected values should be prepared for the next testing gate.

**Closure:** OPEN | **Reviewer:** __________ | **Decision:** PENDING | **Date:** __________
