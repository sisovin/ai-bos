# SE-01 — Risk Treatment & Approval System

**Status: DRAFT — RISK OWNERS NOT ASSIGNED**  
**Source finding:** SE-01 | **Severity:** BLOCKER | **Owner role:** Security & Privacy Reviewer

## ការវាយតម្លៃហានិភ័យ
ចាប់ពី Threat IDs `TM-001` ដល់ `TM-018` ក្នុង 05-THREAT-MODEL.md។ បញ្ជីហានិភ័យ Excel ត្រូវបានបញ្ចូលជាមូលដ្ឋាន ប៉ុន្តែមិនមានការទទួលស្គាល់ដោយអ្នកពិនិត្យទេ។

### សំណើ Risk Scoring Rubric
- Likelihood (L): 1 Very Unlikely, 2 Unlikely, 3 Possible, 4 Likely, 5 Very Likely.
- Impact (I): 1 Minor, 2 Low, 3 Moderate, 4 Major, 5 Critical.
- Score = L × I: 1–4 Low, 5–9 Medium, 10–16 High, 17–25 Critical (proposed, subject to Security approval).
- Residual risk is reassessed after documented controls; do not simply copy inherent score.

## សកម្មភាព
1. តែងតាំង Risk Owner នីមួយៗ (ឈ្មោះ និងតួនាទី)។
2. បញ្ចូល likelihood/impact/score, treatment option, due date, residual risk និង control evidence។
3. ពិនិត្យ Critical/High risk និងកំណត់ no-go controls មុនការធ្វើ implementation ដែលមានហានិភ័យ។
4. Risk acceptance ត្រូវមាន approver, rationale, expiry និង compensating controls; **មិនអាចលាក់ critical risk នៅក្នុង 'accepted' ដោយគ្មានការសម្រេចសិទ្ធិទេ**។
5. ភ្ជាប់ Threat → Control → Test Plan → Evidence → Reviewer ។

## Evidence Checklist
- [ ] EV-SE-01-01 Risk register populated with named owners, deadlines and control plans.
- [ ] EV-SE-01-02 Security-approved scoring rubric / treatment policy.
- [ ] EV-SE-01-03 Signed review decisions, residual risk disposition and blockers.

## Closure test
គ្រប់ risk មាន owner និង disposition; high/critical risk មាន controls/test plan; Security Reviewer អនុម័ត risk register ហើយមិនមាន critical risk ដែលត្រូវបានទទួលយកដោយស្ងៀមស្ងាត់។

**Closure:** OPEN | **Reviewer:** __________ | **Decision:** PENDING | **Date:** __________
