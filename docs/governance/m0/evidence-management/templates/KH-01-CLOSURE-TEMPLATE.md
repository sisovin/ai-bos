# KH-01 — Khmer-first Glossary, UI Copy & Locale Sign-off

**Status: DRAFT — KHMER REVIEW PENDING**  
**Source finding:** KH-01 | **Severity:** BLOCKER | **Owner role:** Khmer Reviewer + UX Designer

## គោលបំណង
បង្កើតពាក្យស្តង់ដារ និងគំរូអត្ថបទ UI ដែលអាចពិនិត្យជាក់ស្តែង មិនគ្រាន់តែសរសេរថា "Khmer-first"។

## Draft glossary (not yet approved)
| English | Proposed Khmer | Reviewed by | Decision |
|---|---|---|---|
| Business Workspace | កន្លែងធ្វើការអាជីវកម្ម | TBD | Pending |
| AI Agent | ភ្នាក់ងារ AI | TBD | Pending |
| Lead Orchestrator | ភ្នាក់ងារសម្របសម្រួលមេ | TBD | Pending |
| Workflow | លំហូរការងារ | TBD | Pending |
| Pending Approval | រង់ចាំការអនុម័ត | TBD | Pending |
| Approve | អនុម័ត | TBD | Pending |
| Reject | បដិសេធ | TBD | Pending |
| Request Revision | ស្នើសុំកែសម្រួល | TBD | Pending |
| Data Validation | ការផ្ទៀងផ្ទាត់ទិន្នន័យ | TBD | Pending |
| Monthly Operational Report | របាយការណ៍ប្រតិបត្តិការប្រចាំខែ | TBD | Pending |
| Missing Data | ទិន្នន័យខ្វះ | TBD | Pending |
| Permission Denied | គ្មានសិទ្ធិចូលប្រើ | TBD | Pending |
| Audit Log | កំណត់ហេតុសវនកម្ម | TBD | Pending |

## UI strings to approve
- Navigation: ទំព័រដើម, អាជីវកម្ម, ភ្នាក់ងារ AI, លំហូរការងារ, របាយការណ៍, ការអនុម័ត, ការកំណត់។
- Task states: កំពុងដំណើរការ, រង់ចាំការអនុម័ត, បានបញ្ចប់, បរាជ័យ, បានបោះបង់។
- Error: `អ្នកមិនមានសិទ្ធិចូលប្រើធនធាននេះទេ។`
- Approval confirmation: `តើអ្នកពិតជាចង់អនុម័តសកម្មភាពនេះឬ?`
- Missing evidence: `មិនទាន់មានភស្តុតាងគ្រប់គ្រាន់សម្រាប់ការអនុម័ត។`

## Locale conventions (proposed; require decision)
- Canonical dates stored in UTC, displayed in Asia/Phnom_Penh.
- Use `km-KH` as default locale; support `en-US` through i18n catalog.
- Decide whether display uses Khmer or Arabic digits and month names, without altering database values.
- Test mixed Khmer/English strings, Unicode input, line wrapping, mobile and accessibility.

## Evidence Checklist
- [ ] EV-KH-01-01 Reviewer-approved glossary with terms and version.
- [ ] EV-KH-01-02 Reviewed UI string catalog (nav/error/approval/task states).
- [ ] EV-KH-01-03 Approved locale convention + human sign-off.

## Closure test
Khmer Reviewer approves terminology, UI string examples and locale conventions, with traceable version/hash. Screen rendering and accessibility verification occur during M2/M8 implementation gates.

**Closure:** OPEN | **Reviewer:** __________ | **Decision:** PENDING | **Date:** __________
