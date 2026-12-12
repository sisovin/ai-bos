# EV-PM-02-02 — Attestation Submission & Technical Provenance Review v0.1

**Status:** SUBMITTED / TECHNICALLY CHECKED / HUMAN EVIDENCE DECISION RECORDED SEPARATELY (APPROVED, CONDITIONAL; independent hash re-check PASSED 2026-12-13; see decision form)
**Finding:** PM-02 (BLOCKER, remains OPEN) | **M0:** NO-GO | **M1:** NOT AUTHORIZED
**Prepared by:** ChatGPT, AI-assisted technical evidence registrar (not an independent human reviewer)
**Scope:** Owner's conflict-of-interest and authority/permissions working-procedure attestation only.

## A. Canonical source and provenance

| Property                                   | Recorded value                                                                                          |
| ------------------------------------------ | ------------------------------------------------------------------------------------------------------- |
| Evidence ID                                | `EV-PM-02-02`                                                                                         |
| GitHub original decision                   | https://github.com/sisovin/ai-bos/pull/4#issuecomment-7652723066                                        |
| GitHub comment ID                          | `7652723066`                                                                                          |
| GitHub actor shown                         | `sisovin` (GitHub account attribution; legal identity not independently certified)                    |
| Owner named in decision                    | Chieng Sisovin                                                                                          |
| Comment created                            | `2026-12-12T13:49:45Z`                                                                                |
| Last edit at evidence capture              | `2026-12-12T14:45:06Z`                                                                                |
| Reviewed PR head (as stated by owner)      | `be92d59f8a45e002a18056d979de848513ba88a5`                                                            |
| PR #4 merge                                | `6054ee9251013b26c60837dda69b7b94816657d1` (merged 2026-12-12T13:26:05Z)                              |
| Source comment-body bytes                  | **6,065** (UTF-8, preserve source line endings)                                                   |
| Source comment-body SHA-256                | `528e73a0c156eefeca4f6512e985b2833761a5a2f99998a5926e6e936fdd3f3e`                                    |
| Exact comment text snapshot                | [EV-PM-02-02_OWNER_COMMENT_SNAPSHOT_v0.1.md](EV-PM-02-02_OWNER_COMMENT_SNAPSHOT_v0.1.md)                 |
| Separate evidence review decision template | [EV-PM-02-02_HUMAN_EVIDENCE_REVIEW_DECISION_v0.1.md](EV-PM-02-02_HUMAN_EVIDENCE_REVIEW_DECISION_v0.1.md) |

**Provenance caution:** The snapshot file is created by an AI-assisted GitHub tool from the existing owner-attributed public comment. It is **not itself** a new personally signed owner decision. The source GitHub comment is the primary authenticated reference; its editable content was captured as it existed at the recorded last-edit timestamp. Any later comment edit invalidates source-body equality with this snapshot until rechecked.

## B. Related document version / integrity checks

Document hashes below were recomputed over repository file content obtained from GitHub at `main` commit `117ad309851d1a3cbbe2e04efce4e850e95523ea` using a deterministic SHA-256 implementation that passed the standard `abc` test vector. Byte lengths also matched GitHub's tree blob sizes.

| Document                                               | Exact bytes | Recomputed SHA-256                                                   | Against existing manifest |
| ------------------------------------------------------ | ----------: | -------------------------------------------------------------------- | ------------------------- |
| `m0-2/pm-02/PM-02_PERMISSION_AND_SOD_MATRIX_v0.1.md` |       5,644 | `6e82ac00a4b1cf4fa13b803308451d70e012a12987dc3cd34b355b60eb6b979f` | MATCH                     |
| `m0-2/pm-02/PM-02_AUTHORITY_REGISTER_v0.1.md`        |       6,147 | `9b59222f2c3ec04f0c754aff3b1085fe93fcc0dab3b1d31a98d321528b37bd12` | MATCH                     |
| `m0-2/pm-02/M0-2_WORKSTREAM_HANDOFFS_v0.1.md`        |      11,525 | `4e4fbae83255d77298f218d12588e9a7ea6cc491a0e09a015d536ebb1cd6878b` | OLD MANIFEST OUTDATED     |
| `m0-2/pm-02/README.md`                               |       3,187 | `89139088bb23cd330375febb6366a0d6f7487286f17f1ecbd353d1861e73cfc2` | OLD MANIFEST OUTDATED     |

Source of SHA-256 input: GitHub file contents, not a quoted digest or assumed local disk file. The separate `manifest.json` correction is part of the **proposed** PR, not a claim that `main` was updated.

## C. Evidence-content checks

- **FOUND:** explicit owner authority basis, role, authority boundaries, and limitations.
- **FOUND:** disclosed structural single-owner self-review conflict; additional material conflicts declared as none known beyond that limitation.
- **FOUND:** accepted version/hash, separation-of-duties, privacy, critical-risk and human decision compensating controls.
- **FOUND:** the decision is `APPROVED AS WORKING GOVERNANCE PROCEDURE`, not an approved milestone gate.
- **FOUND:** source comment says `PM-02 OPEN`, `M0 NO-GO`, `M1 NOT AUTHORIZED`, and correctly acknowledges merged PR #4.
- **NOT CONFIRMED:** independent qualified human reviewer identity, legal identity verification, F1–F5 artifact-specific review decisions, or all PM-02 closure evidence.
- **NOT RUN:** application/runtime/security tests or live provider operations; documentary review only.

**AI technical recommendation:** `REGISTER AS SUBMITTED; READY FOR A SEPARATE HUMAN EVIDENCE REVIEW`. Do not mark the evidence `HUMAN_ACCEPTED`, mark PM-02 closed, issue M0 GO, or authorize M1.

## D. Verification instructions for the human reviewer

Fetch the actual Git blob bytes, not a re-formatted copy, and recompute SHA-256; example from the PR branch/repository with Python:

```powershell
python -c "import subprocess,hashlib; p='docs/governance/m0/evidence-management/evidence/PM-02/EV-PM-02-02_OWNER_COMMENT_SNAPSHOT_v0.1.md'; b=subprocess.check_output(['git','show','HEAD:'+p]); print(len(b),hashlib.sha256(b).hexdigest())"
```

Expected: `6065 528e73a0c156eefeca4f6512e985b2833761a5a2f99998a5926e6e936fdd3f3e` if the captured snapshot is byte-identical to the source comment. Independently re-fetch the source comment and compare its `body` text and `updated_at` timestamp; if changed, create a new evidence revision.

The human reviewer must inspect the actual permission/conflict matrix, evidence scope and any applicable independent specialist requirement. Complete the [separate decision record](EV-PM-02-02_HUMAN_EVIDENCE_REVIEW_DECISION_v0.1.md) only after review.

## E. Decision boundaries

`SUBMITTED` is not `HUMAN_ACCEPTED`. The source owner declaration explicitly approves only the working procedure. `EV-PM-02-01` remains draft; `EV-PM-02-03` remains missing. The presence of this document and its GitHub commit is not a formal independent sign-off. `PM-02 OPEN / M0 NO-GO / M1 NOT AUTHORIZED`.
