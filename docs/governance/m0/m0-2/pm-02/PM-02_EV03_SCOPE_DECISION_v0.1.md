# PM-02 — EV-PM-02-03 Scope Interpretation Record v0.1 (Option A)

**Finding:** PM-02 (BLOCKER), **OPEN** | **Gate:** M0 NO-GO | M1 NOT AUTHORIZED
**Recorded:** 2026-12-14 (ICT) by the AI registrar
**State:** OWNER CHOICE RELAYED BY AI / AUTHENTICATED OWNER ATTESTATION PENDING

## 1. The question

[PM-02 closure template](../../evidence-management/templates/PM-02-CLOSURE-TEMPLATE.md) requires `EV-PM-02-03`: "Individual reviewer decision records with document version/hash". This can be read in two ways:

| Option | Meaning |
|---|---|
| **A** | Each review function F1–F5 must record **APPROVE** for its exact, hash-bound artifact. |
| B | Each function records a real hash-bound decision. The outcome can be APPROVE, REQUIRE CHANGES or BLOCKED. |

## 2. Owner choice

On 2026-12-14 the Project Owner, Chieng Sisovin, chose **Option A** in a Claude Code chat session. The AI registrar recorded the choice. This chat statement shows intent only. It is not an authenticated record. The owner must confirm it in a personally posted GitHub comment (see section 5) before it governs the closure assessment.

The AI recommended Option B. The owner's decision prevails, and this record preserves the dissent.

## 3. Consequences of Option A (derived from existing records)

1. **EV-PM-02-03 is accepted only when all five functions record APPROVE.** REQUIRE CHANGES, REJECT, BLOCKED or DEFER for any function leaves EV-PM-02-03 incomplete. PM-02 then stays OPEN.
2. **PM-02 closure moves after the other five blockers.** The F2–F5 artifacts depend on AR-01, SE-01, SE-04, DO-01 and KH-01, which are all OPEN. An honest APPROVE needs those blockers resolved first, or at least their content decisions made. PM-02 therefore closes last among the six blockers, not in Wave 1.
3. **F2, F3 and F4 need a qualified independent reviewer.** In [the EV-PM-02-02 decision](../../evidence-management/evidence/PM-02/EV-PM-02-02_HUMAN_DECISION_COMMENT_SNAPSHOT_v0.1.md) (Item 5), the owner stated that independent specialist review "remains required where applicable for F2, F3 and F4". Under Option A, an owner-only APPROVE for these functions is not sufficient. Until a qualified reviewer is actually engaged, each of these records is `BLOCKED_EXTERNAL_ASSURANCE_REQUIRED`, and PM-02 cannot close.
4. **One record serves two purposes.** An F1–F5 APPROVE record is also the "signed approval/review record" for `M0-AC-014`–`M0-AC-018` in RC2 `06-ACCEPTANCE-CRITERIA.md`. Register one record per function, cross-referenced to both IDs. Do not sign twice.
5. **Hash binding happens at decision time.** The RC2 documents will likely be revised while the five blockers are resolved. The approved hash must be that of the exact version actually approved, not the RC2 preparation baseline.
6. **EV-PM-02-01 and EV-PM-02-02 are unaffected.** Authority and conflict records establish who may review. They should be completed now, because the F1–F5 reviews depend on them.

## 4. What this record does not do

It does not change RC2 source files, the tracker, the issue register or any status. It does not close PM-02, approve any document, appoint an independent reviewer, or authorize M0 GO or M1.

## 5. Owner attestation required

The owner should post one comment personally from `sisovin` on the relevant PR. The comment states:

- Option A is the governing interpretation of EV-PM-02-03.
- Consequences 1–5 above are understood and accepted, or any objection is stated.
- The commit SHA and SHA-256 of this file as reviewed.

**Status:** CHOICE RECORDED / NOT AUTHENTICATED / PM-02 OPEN / M0 NO-GO.
