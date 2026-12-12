# PM-02 — Evidence, Authentication and Closure Control Protocol v0.1

**Finding:** PM-02 (BLOCKER) | **Gate:** OPEN / M0 NO-GO | **Control version:** v0.1 (review draft)

## 1. Mandatory evidence mapping

All three IDs are reserved by the existing [PM-02 closure template](../../evidence-management/templates/PM-02-CLOSURE-TEMPLATE.md). Preparation records under this PM-02 folder are **candidate documentation, not automatically accepted evidence**.

| Evidence ID | Required artifact | Draft source created here | Present verified evidence? | Who decides? |
|---|---|---|---|---|
| EV-PM-02-01 | Named roster and actual appointment / authority | [Authority Register](PM-02_AUTHORITY_REGISTER_v0.1.md) | **NO**: owner identity established, independent appointment/signature pending | Sole owner; qualified independence question unresolved |
| EV-PM-02-02 | Permission/delegation/conflict-of-interest matrix | [Permission Matrix](PM-02_PERMISSION_AND_SOD_MATRIX_v0.1.md) | **NO**: conflict disclosed, human attestation pending | Sole owner with explicit conflict declaration |
| EV-PM-02-03 | Per-function **actual** reviewer decision records referencing version and hash | [Blank Review Record](PM-02_REVIEW_DECISION_TEMPLATE_v0.1.md) | **NO**: no signed/attested per-function decisions provided | Sole owner; independent sign-off cannot be simulated |

The required drop folder remains [evidence/PM-02](../../evidence-management/evidence/PM-02/README.md). Do **not** add this document to a folder as if its existence closed the finding. The current tracker is `evidence-management/AI-BOS_M0_Evidence_Tracker_v0.1.1.xlsx`; v0.1 remains a frozen original.

## 2. Evidence state machine and minimum metadata

`PLANNED -> PREPARED -> SUBMITTED -> INDEPENDENTLY_HASH_CHECKED -> REVIEWED -> HUMAN_ACCEPTED/REJECTED -> CLOSURE_PROPOSED -> CLOSURE_AUTHORIZED`.

No skip from prepared document to verified evidence.

Every evidence row must record: immutable evidence ID, requirement/finding ID, canonical artifact path, producer, version/commit, exact byte count, SHA-256 of **actual bytes**, source provenance, reviewer identification, conflict status, reviewed content/decision, human-authenticated reference, timestamps/timezone, limitations and downstream acceptance criteria.

**Cryptography:** independently recompute SHA-256 from the actual downloaded artifact and check exact byte length; entering a 64-character hash or selecting a workbook `Match` flag does **not** compute it. The evidence tracker is a metadata calculator, not an external-file hash engine.

**Signature:** a human review must refer to the exact signed/attested artifact and GitHub review link or a signed PDF. Chat assertion alone can establish intent but must not be represented as an independent professional certificate. A GitHub `COMMENTED` owner review may be evidence of a scoped decision **only if its body explicitly identifies the decision**; do not relabel it `APPROVED` unless the platform genuinely records that state.

## 3. The three PM-02 deliverable gates

**Gate G1: Authority / appointment (EV-PM-02-01).**
- Identify sole owner, review functions and backup delegation explicitly.
- Verify project authority source, GitHub account ownership linkage and scope.
- Record absence of appointed other human reviewers and any independence requirement.
- Reviewer must sign/attest the exact roster revision.

**Gate G2: Permission/conflict (EV-PM-02-02).**
- Human explicitly declares the fact of self-review and any material financial/operational conflicts.
- Approve or reject compensating measures, not a fiction of independent review.
- Establish AI permissions, risk approval thresholds, provider egress prohibitions and no implicit delegation.
- Recheck the accepted controls against the 20 mandatory work-packet fields.

**Gate G3: Five-function decisions (EV-PM-02-03).**
- Produce a separate actual record for F1–F5 for each exact PRD/SRS, architecture/ADR, threat/privacy, domain/KPI and Khmer artifact.
- Each record includes author/reviewer overlap, dissent and qualifications, source versions/hashes, test results or NOT RUN, owner decision, date, expiry and GitHub authenticated decision reference.
- Where qualified independent assurance is required but unavailable, record `BLOCKED_EXTERNAL_ASSURANCE_REQUIRED`, not approval.
- Do not infer that five functions => five independent humans.

## 4. Minimum closure acceptance tests

| Test | Expected outcome | Current |
|---|---|---|
| PM02-T01 | Owner identity and authority documented, attested | PARTIAL: name known, attestation missing |
| PM02-T02 | Five distinct review functions with one human and honest independence label | DOCUMENTED, not signed |
| PM02-T03 | Delegation, allowed tools, data classification, review conflicts recorded | DRAFT |
| PM02-T04 | All 3 evidence IDs have independently rehashed, human-reviewed artifacts | FAIL / NOT COMPLETE |
| PM02-T05 | Actual F1–F5 decision records referencing exact reviewed hashes | FAIL / NOT COMPLETE |
| PM02-T06 | Unresolved independent assurance and critical risk remain blockers | POLICY DEFINED, implementation not independently tested |
| PM02-T07 | No source RC2 or tracker record falsely updated to CLOSED/PASS | REQUIRED for branch acceptance |
| PM02-T08 | Actual owner finding-level closure decision captured | PENDING |

**PM-02 cannot be marked CLOSED** until all applicable tests and explicit owner closure evidence pass. The current result is **NOT READY FOR CLOSURE**.

## 5. Human actions required to finish PM-02

1. Owner reviews and attests the exact appointment roster, including the GitHub authority reference and independence limitation.
2. Owner fills and signs conflict/permission decision with explicit boundaries.
3. Owner completes F1–F5 reviews with real artifact versions, test/analysis evidence and actual decisions.
4. SHA-256 and size are recalculated from actual files by an independently reproducible procedure.
5. Owner records a distinct `PM-02 CLOSE / REMAIN OPEN` decision with verified evidence. All other blocking criteria remain independently gated.

**Not claimed:** signed evidence, independent specialist assurance, executed security tests, successful provider integrations, closure of PM-02, final M0 GO or permission for M1.
