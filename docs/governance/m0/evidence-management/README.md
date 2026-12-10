# AI-BOS M0 Blocker Remediation & Evidence Control

**Package:** Evidence Management v0.1 with audited tracker revision v0.1.1  
**Baseline:** AI-BOS M0 v0.0.2-RC2 Owner-Acknowledged  
**Status:** Preparation only / M0 NO-GO

## How to use

- Read `M0-REMEDIATION-EVIDENCE-SOP_KH.md` first.
- Use `AI-BOS_M0_Evidence_Tracker_v0.1.1.xlsx` as the active tracker.
- Keep `AI-BOS_M0_Evidence_Tracker_v0.1.xlsx` as the original v0.1 source version for traceability; do not use it as the active gate calculator.
- Use `templates/*-CLOSURE-TEMPLATE.md` to prepare remediation artifacts.
- Place actual reviewed evidence under `evidence/<BLOCKER-ID>/`. The README files in those folders are instructions only; they are not closure evidence.
- Review `governance/M0-ACCEPTANCE-SEQUENCING-ERRATUM.md`; its interpretation requires human acknowledgement.
- Use `governance/M0-FINAL-GATE-DECISION.md` for the final human decision record.

## Tracker coverage

The workbook has nine sheets: Dashboard, Blocker Actions, Evidence Register, Review Signoffs, Risk Register, M0 Acceptance, Decision Register, Instructions, and All Findings.

It tracks:
- 6 blockers and 21 required evidence slots.
- 5 human review functions.
- 18 threats and their risk-treatment completeness.
- 20 M0 acceptance criteria: AC-001–019 are pre-decision; AC-020 records the final decision.
- 25 total findings: 6 BLOCKER, 11 HIGH, 8 MEDIUM.

## Important verification limits

- `VALID` requires the reviewer to record a manual SHA-256 `Match` after recomputing the hash from the actual file. Excel does not read the file or compute its hash.
- Formula results are workflow checks, not cryptographic proof, content review, or human signature verification.
- The final dashboard checkpoint means “ready for human final decision,” not “M0 GO.”
- The 18 risk-treatment rows must have owner, likelihood, impact, residual risk, due date, decision, reviewer, and decision date before the risk-completeness count reaches 18.
- All 25 findings remain open until human-reviewed closure or an authorized, time-bound deferral.

## Source snapshots

`source/` contains exact copies of selected RC2 source documents. The complete RC2 document set remains under `../rc2/docs/`.
