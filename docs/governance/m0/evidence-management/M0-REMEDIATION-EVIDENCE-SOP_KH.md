# AI-BOS M0 — ការណែនាំដោះស្រាយ Blockers ទាំង ៦ និងប្រព័ន្ធ Evidence Register

**Package:** `AI_BOS_M0_Blockers_Evidence_System_v0.1`  
**Baseline:** `AI_BOS_M0_v0.0.2-RC2_OwnerAcknowledged`  
**Date:** ១០ ធ្នូ ២០២៦  
**Current milestone:** M0 — Requirements & Architecture  
**Status:** **REMEDIATION PREPARATION ONLY / M0 NO-GO**

## 1. លទ្ធផលការផ្ទៀងផ្ទាត់
ប្រភពផ្ទាល់គឺ `../rc2/docs/09-ISSUE-REGISTER.csv` ក្នុង RC2 Owner-Acknowledged។ មាន findings ២៥ ចំណុច (BLOCKER ៦, HIGH ១១, MEDIUM ៨) ហើយ **មិនមាន blocker ណាមួយត្រូវបានបិទដោយមានភស្តុតាងមនុស្សនៅឡើយ**។ ការយល់ព្រមរបស់ Project Owner លើ RC2 មានសុពលភាពជាការទទួលស្គាល់ working baseline ប៉ុន្តែមិនមែន final M0 GO។

## 2. Blocker closure plan
| ID | Priority action | Human accountable role | Evidence IDs | Exit rule |
|---|---|---|---|---|
| PM-02 | តែងតាំងអ្នកពិនិត្យ បែងចែកសិទ្ធិ និងប្រមូល sign-offs | Project Owner | EV-PM-02-01..03 | Reviewer identities, authority, conflicts និង decisions បានបញ្ជាក់ |
| AR-01 | អនុម័ត tenant hierarchy, ERD និង cross-business access rules | Principal Architect + Owner | EV-AR-01-01..04 | Architecture/security reviewers approve canonical ownership and permissions |
| SE-01 | ដាក់ Risk Owners, Scoring, Mitigations, Residual Risk និង sign-off | Security & Privacy | EV-SE-01-01..03 | 18 threats assessed; critical risk unresolved = blocker |
| SE-04 | អនុម័ត data classification, provider allowlist, terms, regions, retention | Privacy + Project Owner | EV-SE-04-01..04 | No sensitive egress until signed policy, exact provider terms verified |
| DO-01 | អនុម័ត data dictionary, numerator/denominator, missingness, source | Domain/M&E Lead | EV-DO-01-01..04 | Every pilot KPI formally defined and signed by domain owner |
| KH-01 | អនុម័ត glossary, UI copy និង locale conventions | Khmer Reviewer + UX | EV-KH-01-01..03 | Reviewer-approved wording/locale baseline |

## 3. វិធីប្រើ Excel Evidence Tracker
Workbook សម្រាប់ប្រើបច្ចុប្បន្ន `AI-BOS_M0_Evidence_Tracker_v0.1.1.xlsx` មានផ្ទាំង៖ (កំណែដើម v0.1 ត្រូវបានរក្សាទុកសម្រាប់ traceability)

1. **Dashboard** — សង្ខេបស្ថានភាព និង readiness **មិនមែន** human final approval។
2. **Blocker Actions** — សកម្មភាព ដំណើរការ អ្នកទទួលខុសត្រូវ និងលក្ខខណ្ឌបិទ blocker។
3. **Evidence Register** — Evidence IDs, ទីតាំងឯកសារ, SHA-256, កំណែ, submitter, independent reviewer និងសេចក្តីសម្រេច។
4. **Review Signoffs** — ៥ function ជំនាញ, conflict check, សិទ្ធិអនុម័ត, signed artifact និង decision date។
5. **Risk Register** — TM-001..018, risk owner, scoring/mitigation/residual/review។
6. **M0 Acceptance** — M0-AC-001..019 ជា pre-decision criteria; M0-AC-020 ជាកំណត់ត្រាសេចក្តីសម្រេចចុងក្រោយ។
7. **Decision Register** — សេចក្តីសម្រេចស្ថាបត្យកម្ម/គោលការណ៍ដែលត្រូវបិទ។
8. **All Findings** — កត់ត្រាការបិទ ឬពន្យារបញ្ហា HIGH/MEDIUM ចំនួន ១៩; Blocker ៦ ភ្ជាប់ទៅ Blocker Actions។
9. **Instructions** — SOP និងនិយមន័យ status។

## 4. Evidence submission protocol (ចាំបាច់)
1. **Create:** Owner រៀបចំឯកសារតាម template; បំពេញ Source Reference, Document Version, Requirement/Finding ID និង status Draft។
2. **Review:** ម្ចាស់ឯកសារបញ្ចូនទៅ reviewer ដែលបានតែងតាំង; reviewer ពិនិត្យ actual content និង testable criteria។
3. **Freeze:** ដាក់ឯកសារក្នុងថត `evidence/<BLOCKER-ID>/` ឬ repository path ដែលមាន access control; កំណត់ version និង SHA-256 នៃ bytes ដែលបាន review។ អ្នកពិនិត្យត្រូវគណនា hash ពីឯកសារពិតឡើងវិញ ហើយកំណត់ `Hash verification = Match` មិនមែនគ្រាន់តែបញ្ចូលខ្សែអក្សរ ៦៤ តួទេ។
4. **Register:** ក្នុង Evidence Register បញ្ចូល exact path/URL, hash, version, submitter, date, reviewer, decision date; កំណត់ `Hash verification = Match` តែបន្ទាប់ពី recompute hash និងប្រៀបធៀបបានត្រឹមត្រូវ រួចទើបកំណត់ស្ថានភាព `Verified`។
5. **Close:** Blocker Owner កំណត់ `Closed` តែបន្ទាប់ពី evidence rows គ្រប់ចំនួនត្រូវ `VALID`, reviewer ផ្តល់ `Approved` និងមានកំណត់ត្រាជាក់ស្តែង។
6. **Audit:** QA ផ្ទៀងផ្ទាត់ឯកសារមិនបានប្រែប្រួល (recompute SHA-256), IDs, decisions និង traceability។
7. **Gate:** ពិនិត្យ Dashboard ត្រូវមាន Blockers PASS ទាំង៦, Reviewer Signoffs PASS ទាំង៥, Pre-decision M0-AC-001–019 PASS ទាំង១៩, Risk Owners ទាំង១៨បានកំណត់, Risk Treatment Records ទាំង១៨ពេញលេញ និង Critical Risks មានការសម្រេចដែលអនុម័ត។ HIGH/MEDIUM findings ចំនួន១៩ ត្រូវបានបិទ ឬពន្យារដោយមានម្ចាស់ការងារ កាលបរិច្ឆេទ និង human approval ដែរ។ បន្ទាប់មកទើប Project Owner កត់ត្រាសេចក្តីសម្រេចចុងក្រោយ ហើយបំពេញ M0-AC-020។

**សំខាន់៖** Formula `VALID` គ្រាន់តែពិនិត្យ metadata និង manual hash-match flag ប៉ុណ្ណោះ។ វាមិនអាចបើកឯកសារតាម path ឬគណនា SHA-256 ដោយស្វ័យប្រវត្តិក្នុង Excel បានទេ។ Reviewer ត្រូវផ្ទៀងផ្ទាត់ bytes ពិតដោយឧបករណ៍ក្រៅ Excel។

**SHA-256 (Windows PowerShell):** `Get-FileHash -Algorithm SHA256 "path\to\evidence.pdf"`  
**SHA-256 (Linux/macOS):** `sha256sum path/to/evidence.pdf`

## 5. គោលការណ៍ការពារ False Approval
- `Submitted` ≠ `Verified` ≠ `Approved` ≠ `GO`។
- Evidence `VALID` ក្នុង Excel បង្ហាញតែភាពពេញលេញនៃ metadata ដែល reviewer បានកំណត់; វាមិនផ្ទៀងផ្ទាត់មាតិកាឯកសារដោយខ្លួនឯងទេ។
- Formula ក្នុង Dashboard គ្រាន់តែជាការព្រមាន/បញ្ជីត្រួតពិនិត្យ។ Final GO ត្រូវមាន human decision signed នៃ *exact document versions and hashes*។
- មិនអនុញ្ញាតឱ្យយក AI-generated review ដោយខ្លួនឯងជំនួស Security, Domain ឬ Owner sign-off។
- មិនដោះស្រាយ Critical Risk ដោយធ្វើសញ្ញា Accepted ដោយគ្មានការអនុម័តជាក់ស្តែង។
- មិនអនុញ្ញាតការបញ្ជូនទិន្នន័យសុខាភិបាលពិតទៅ provider ខាងក្រៅមុនបានអនុម័ត privacy/security។
- មិនចាប់ផ្តើម M1 ដោយពឹងផ្អែកតែលើកញ្ចប់ឯកសារនេះទេ។

## 6. Review sequence (proposed workflow)
- **Wave 1:** Project Owner តែងតាំងអ្នកពិនិត្យ (PM-02) និងកំណត់ review authority។
- **Wave 2:** Architect + Security សម្រេច AR-01 និង risk register SE-01; Privacy + Owner សម្រេច SE-04។
- **Wave 3:** M&E បំពេញ DO-01; Khmer Reviewer បំពេញ KH-01។
- **Wave 4:** QA cross-check remaining HIGH/MEDIUM findings, M0-AC, revision IDs និង approval records។
- **Wave 5:** Project Owner ចុះ Final Gate Decision; release candidate គួរត្រូវ version/freeze មុនទទួល sign-offs។

## 7. Remaining HIGH/MEDIUM findings
ទោះបិទ Blockers ទាំង៦ ក៏មិនស្មើនឹង M0 GO ដោយស្វ័យប្រវត្តិទេ។ Issues ១៩ ផ្សេងទៀតត្រូវបិទ ឬមាន documented, time-bound, authorized deferral តាម policy។ ក្នុង M0 Acceptance មាន M0-AC-019 ដែលត្រូវការកំណត់ការទទួលស្គាល់ open items។

## 8. Input sources
- `../rc2/docs/09-ISSUE-REGISTER.csv` (authoritative issue register)
- `../rc2/docs/05-THREAT-MODEL.md`
- `../rc2/docs/06-ACCEPTANCE-CRITERIA.md`
- `../rc2/docs/18-PROJECT-OWNER-ACKNOWLEDGEMENT.md`

### Status on preparation
**Six blockers: OPEN. Evidence verified: 0. Human specialist sign-offs: 0. M0 Final: NO-GO.**


## 9. Archive integration audit note

The evidence subpackage manifest is maintained at `MANIFEST_SHA256.json`. The package-level manifest is at `../manifest.json`. The original RC2 source documents are under `../rc2/docs/`; the exact source snapshots used for issue/threat/acceptance/owner-acknowledgement traceability are under `source/`.

The evidence drop folders currently contain README instructions only. They do not contain actual closure evidence. The package therefore remains `M0 NO-GO`.
