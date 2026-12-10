# AI-BOS M0 v0.4 Repository Integration Note

**Target repository:** `sisovin/ai-bos`  
**Integration branch:** `integration/m0-rc2-evidence-v0.4`  
**Source:** User-approved `AI-BOS M0 RC2 Evidence Merge Audited v0.4` package  
**Status:** Integrated on branch for review; not merged to `main`.

## Integration decisions

1. The M0 v0.4 governance documents, evidence controls, erratum, final-decision form, RC2 index, and reconciled manifests are integrated under `docs/governance/m0/`.
2. The uploaded `AI-BOS_M0_Evidence_Tracker_v0.1.1.xlsx` is byte-identical to the tracker already present in the repository (SHA-256 `203df1d816b6bcc3d40b6cb4b30950f2511c53557b2afe8cad4ce7a8b8777611`, 46,935 bytes). No duplicate workbook replacement was necessary.
3. The existing Word gate assessment (`AI-BOS_M0_Gate_Assessment_v0.0.2-RC2_KH.docx`) and `evidence-management/_SEED_REFERENCE.json` were retained rather than silently replaced. Their current repository SHA-256 values and byte lengths are recorded in the updated M0 manifest.
4. The evidence sub-manifest was reconciled to the retained seed reference. The M0 manifest records the reconciled evidence-manifest hash and size.
5. The root repository `README.md`, `.gitignore`, and existing detailed backend/frontend documentation were preserved. The archive's generic root scaffolding was not allowed to overwrite repository-specific project documentation.
6. RC2 source issue-register copies were aligned to the audited package's exact BOM/CRLF byte representation. Other RC2 source documents remain preserved.
7. Existing supplemental audit/merge notes in the evidence-management directory were retained.

## Verification boundary

The original audited ZIP snapshot verified **70/70 archive-root**, **54/54 M0**, and **28/28 Evidence Management** files. These are historical ZIP figures, not the current Git tree inventory. In this corrected PR branch, M0 manifest coverage is **57/57** and Evidence Management manifest coverage is **30/30**, each excluding its own manifest. The M0 manifest includes the Evidence Management manifest and all other M0 files. The retained Word assessment and seed-reference hashes are included.

This is a documentation and governance integration only. No application code, database migrations, runtime configuration, provider integrations, external systems, or deployments were changed. No runtime or application tests are claimed.

## Governance status

**M0 remains NO-GO.** The six blockers remain open; actual blocker-closure evidence and five independent human sign-offs are not supplied by this integration. The integration branch does not authorize M1 implementation or deployment.
