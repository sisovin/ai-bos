# 15 — Khmer-First Localization Standard & Review Pack

**Status:** PROPOSED; Khmer language review pending.

## 1. Localization rules

- Default locale `km-KH`; second locale `en-US` may be added using i18n catalogs, not hard-coded strings.
- Preserve Khmer Unicode source text; normalize search keys carefully without destructive rewriting of source labels.
- Persist timestamps in UTC; display in `Asia/Phnom_Penh` with explicit timezone label for deadlines.
- Numeral formatting (Khmer or Latin digits), date style, currency and pluralization must be approved by the Product Owner and Khmer reviewer.
- Test fallback fonts, line wrapping, input-method composition, search, error messages, screen reader labels and mobile layout.
- Use understandable Khmer labels; display technical term in parentheses when useful.

## 2. Proposed glossary and UI strings

| English term | Proposed Khmer | Review |
|---|---|---|
| Business Workspace | កន្លែងធ្វើការអាជីវកម្ម | Pending |
| AI Agent | ភ្នាក់ងារ AI | Pending |
| Lead Orchestrator | ភ្នាក់ងារសម្របសម្រួលមេ | Pending |
| Workflow | លំហូរការងារ | Pending |
| Pending Approval | រង់ចាំការអនុម័ត | Pending |
| Approve | អនុម័ត | Pending |
| Reject | បដិសេធ | Pending |
| Request Revision | ស្នើសុំកែសម្រួល | Pending |
| Data Validation | ការផ្ទៀងផ្ទាត់ទិន្នន័យ | Pending |
| Monthly Operational Report | របាយការណ៍ប្រតិបត្តិការប្រចាំខែ | Pending |
| Missing Data | ទិន្នន័យខ្វះ | Pending |
| Permission Denied | គ្មានសិទ្ធិចូលប្រើ | Pending |
| Audit Log | កំណត់ហេតុសវនកម្ម | Pending |
| Task Failed | ការងារបរាជ័យ | Pending |
| Task Completed | ការងារបានបញ្ចប់ | Pending |

## 3. Localization UAT checklist

- [ ] Desktop: modern Chromium, Firefox and Safari (where available).
- [ ] Mobile viewport and touch targets.
- [ ] Khmer text wrap/line height and no clipped glyphs.
- [ ] Keyboard-only navigation and screen-reader labels.
- [ ] RTL text not assumed; mixed Khmer/English and numbers display correctly.
- [ ] Date/calendar and numeral styles are consistent with approved convention.
- [ ] All errors, confirmations, approval decisions, tool failures and security messages reviewed.
- [ ] DOCX/PDF reports render with Khmer font fallback (if export is in scope).
- [ ] Search/sort handle Khmer Unicode without corrupting original content.

**Reviewer:** __________________ **Decision:** Pending **Date:** __________
