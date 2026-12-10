# AI-BOS M0 Package Changelog — v0.4

**Date:** 2026-12-10  
**Base:** User-supplied `ai-bos.zip` (M0 v0.0.2-RC2 + Evidence Management v0.1)

## v0.4 — Archive audit and integration corrections

- Corrected RC2 document path references to `rc2/docs/`.
- Rebuilt the package-level M0 SHA-256 manifest to cover the complete M0 package and added a separate archive-root manifest covering all files in the ZIP.
- Rebuilt the Evidence Management manifest to include all files in that subtree.
- Preserved original RC2 source documents `01`–`18` unchanged.
- Preserved the original Evidence Tracker v0.1 and added audited tracker v0.1.1.
- Added manual independent SHA-256 match fields for evidence artifacts and reviewer sign-off artifacts.
- Added explicit completeness checks for all 18 threat-treatment records.
- Separated pre-decision M0-AC-001–019 from final decision record M0-AC-020 and added a proposed, separately reviewable erratum without editing the original RC2 source docs.
- Updated M0 README, milestone charter, Khmer evidence SOP, final gate form, and Word gate assessment.
- Added repository-root README, `.gitignore`, scaffold READMEs, and RC2 folder README.
- Added this audit report and package changelog.

## Preserved / not changed

- Original RC2 source documents `rc2/docs/01`–`rc2/docs/18`.
- Original Evidence Tracker v0.1.
- Source snapshot files under `evidence-management/source/`.
- No backend/frontend code, database, secrets, environment files, Git history, external systems, or deployment settings were created or modified.

## Current governance state

25 findings remain open (6 BLOCKER, 11 HIGH, 8 MEDIUM). Actual closure evidence and human sign-offs remain absent. M0 remains NO-GO; M1 is not authorized.


## v0.4.1 — PR #1 manifest inventory correction (2026-12-10)

- Corrected M0 manifest scope from 54 entries to **57/57 repository files**, excluding its own manifest.
- Corrected Evidence Management manifest scope from 28 to **30/30 repository files**, excluding its own manifest.
- Included previously omitted integration note and audit/merge documents; recomputed affected SHA-256 values and sizes.
- Distinguished original archive snapshot counts (70/70, 54/54, 28/28) from final integrated repository coverage (57/57, 30/30).
- Corrected M0 README approval-status grammar. M0 remains **NO-GO**.
