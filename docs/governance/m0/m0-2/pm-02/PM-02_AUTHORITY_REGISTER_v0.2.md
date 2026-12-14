# PM-02 — Single-Human-Owner Authority & Review-Function Register v0.2

**Issue:** PM-02 — BLOCKER | **M0.2 parent:** [Issue #2](https://github.com/sisovin/ai-bos/issues/2)
**Prepared:** 2026-12-10 (v0.1) | **Revised:** 2026-12-14 (v0.2, AI-prepared)
**State:** CANDIDATE EVIDENCE FOR `EV-PM-02-01` / OWNER ATTESTATION PENDING
**Milestone decision:** M0 NO-GO | M1 NOT AUTHORIZED
**Supersedes for EV-PM-02-01:** [v0.1](PM-02_AUTHORITY_REGISTER_v0.1.md) (SHA-256 `9b59222f2c3ec04f0c754aff3b1085fe93fcc0dab3b1d31a98d321528b37bd12`, 6,147 bytes). v0.1 remains unchanged because EV-PM-02-02 is bound to its hash.

## 0. Revision note (v0.1 → v0.2)

- Fulfils the follow-up condition of the EV-PM-02-02 human decision ([PR #11 comment 7656844610](https://github.com/sisovin/ai-bos/pull/11#issuecomment-7656844610), Item 6): section 6 preparation-time fields are updated.
- Section 2 now cites the owner's authenticated authority and conflict statements instead of chat declarations.
- Section 3A adds the roster in the format required by the [PM-02 closure template](../../evidence-management/templates/PM-02-CLOSURE-TEMPLATE.md), with an explicit substitute rule.
- Section 3 reflects the owner's Option A choice for EV-PM-02-03 ([scope record](PM-02_EV03_SCOPE_DECISION_v0.1.md)).
- No facts were added that the owner has not stated in an authenticated record. Fields still awaiting the owner are marked **PENDING OWNER**.

## 1. Source-derived obligations

- RC2 `07-TRACEABILITY-REVIEW-APPROVAL.md` OD-012: name accountable reviewers and approval authority.
- RC2 `09-ISSUE-REGISTER.csv`: PM-02 is a BLOCKER, remains OPEN, with human reviewer decision PENDING.
- RC2 `10-HUMAN-SIGNOFF-FORM.md`: five distinct reviewer-function decisions are required and currently blank.
- `evidence-management/templates/PM-02-CLOSURE-TEMPLATE.md`: `EV-PM-02-01` roster, `EV-PM-02-02` authority/conflict matrix, `EV-PM-02-03` individual version/hash-bound human decisions.
- Owner-adopted [GOV-DEC-001](../../proposals/GOV-DEC-001_Owner_Adoption_Record.md) and [GOV-CHG-001](../../proposals/GOV-CHG-001_Single-Owner_AI-Assisted_Review_Amendment_v1.0.md): five *review functions*, **one human**; no assertion of five independent people.

## 2. Named human authority

| Field | Record | Assurance / source |
|---|---|---|
| Human Project Owner | លោក ជឿង ស៊ីសូវិន (Chieng Sisovin) | Authenticated: [PR #4 comment 7652723066](https://github.com/sisovin/ai-bos/pull/4#issuecomment-7652723066) §1 (EV-PM-02-02, HUMAN_ACCEPTED) |
| Authority basis | Founder, sole Human Project Owner and administrator of the project and of repository `sisovin/ai-bos` | Owner statement in the same comment, §1. No external legal or corporate record verified. |
| Authority scope | Project strategy, requirements, architecture, resource allocation, governance, risk management, milestone acceptance, implementation authorization | Same comment, §1. Subject to the limitations in section 4. |
| Professional background | Public Health and AI | Self-declared; no external credential verification performed |
| GitHub reviewing login | `sisovin` (`author_association: OWNER`) | GitHub API metadata on comments 7652723066 and 7656844610. Legal identity binding is **not independently verified**. |
| Other humans appointed | None | Owner-confirmed sole-human project |
| Deputy / substitute | **None designated** | Vacancy rule: if the owner is unavailable, all approvals stop. No AI or other person substitutes. |
| Independent specialist reviewer | **None appointed** | Required where applicable for F2, F3, F4 (owner, PR #11 comment, Item 5) |
| Conflict declaration | Structural self-review conflict; no additional material conflicts known | Authenticated: PR #4 comment §2; accepted as EV-PM-02-02 |

## 3. Five review functions

Under the owner's Option A choice, each function's EV-PM-02-03 record must be **APPROVE** for its exact, hash-bound artifact.

| Function ID | Review perspective | Sole human decision authority | Independent qualified reviewer | Artifacts to approve (RC2 baseline) | M0-AC | Approval status |
|---|---|---|---|---|---|---|
| F1 | Product / Project Management | Chieng Sisovin | Not required (owner, Item 5 scope) | `01-PRD.md`, `02-SRS.md` | 014 | PENDING |
| F2 | Architecture / ADR / tenant isolation | Chieng Sisovin | **Required — NOT APPOINTED** | `03-SYSTEM-ARCHITECTURE.md`, `04-ADR.md` | 015 | BLOCKED_EXTERNAL_ASSURANCE_REQUIRED; AR-01 OPEN |
| F3 | Security / Privacy / risk | Chieng Sisovin | **Required — NOT APPOINTED** | `05-THREAT-MODEL.md` | 016 | BLOCKED_EXTERNAL_ASSURANCE_REQUIRED; SE-01, SE-04 OPEN |
| F4 | Healthcare & NGO / Monitoring & Evaluation | Chieng Sisovin | **Required — NOT APPOINTED** | `14-PILOT-DATA-DICTIONARY-TEMPLATE.md` | 017 | BLOCKED_EXTERNAL_ASSURANCE_REQUIRED; DO-01 OPEN |
| F5 | Khmer Localization / UX | Chieng Sisovin | Not required (owner, Item 5 scope) | `15-KHMER-LOCALIZATION-REVIEW.md` | 018 | PENDING; KH-01 OPEN |

Item 5 named only F2, F3 and F4 as requiring independent review. The F1 and F5 entries record that scope. The owner can extend it.

The table identifies **five functions**, not five qualified, independent people. AI names in earlier versions were **proposed tasks**, not a claim that any AI was invoked.

## 3A. Roster in closure-template format

| Role | Name | Authority | Substitute | Conflict status | Decision/date |
|---|---|---|---|---|---|
| Project Owner | Chieng Sisovin | Final M0 gate; F1 | None (approvals stop) | Structural self-review, disclosed (EV-PM-02-02) | Pending (EV-PM-02-03) |
| Principal Architect | Chieng Sisovin (function F2) | Architecture/ADR review | None | Self-review, not independent; independent reviewer required, not appointed | Pending |
| Security & Privacy | Chieng Sisovin (function F3) | Threat/privacy controls | None | Self-review, not independent; independent reviewer required, not appointed | Pending |
| Healthcare & NGO / M&E | Chieng Sisovin (function F4) | Data/KPI/report approval | None | Self-review, not independent; independent reviewer required, not appointed | Pending |
| Khmer Localization & UX | Chieng Sisovin (function F5) | Glossary/UI/locale approval | None | Self-review, not independent | Pending |

## 4. Owner authority boundaries

**Permitted as owner-controlled review work:** select requirements, prepare source-backed drafts, assign AI analysis under approved work packets, request independent critique, open GitHub issues/PRs, approve or reject exact reviewed changes, schedule review, preserve evidence.

**Requires separate explicit action-specific authorization:** PR merge, deployment, provider API spending, secrets, protected data access, destructive or production actions, external publications, any action that changes live systems.

**Cannot be presumed from project ownership alone:** independence of specialist review, legal/regulatory compliance, risk resolution, executed tests, signed architecture/security acceptance, any `M0-AC` PASS, final M0 GO or M1 start.

**Owner-stated limitations (PR #4 comment §1):** compliance with legal, regulatory, security, privacy and data-protection requirements; no replacement of independent qualified assessment where required; AI functions have no approval authority; critical security, privacy and governance requirements cannot be bypassed by unilateral owner approval.

## 5. Structural independence and escalation

The owner also authors and assesses parts of the design, so **self-review is unavoidable**. Compensating measures can detect errors but cannot create independent human assurance:

1. Record AI sources and model runs *only when actually executed*.
2. Require at least one dissent-oriented second-model analysis for material architecture/privacy/security choices, when it is available and separately authorized.
3. Verify exact document/commit hashes and execute deterministic negative/positive tests where applicable.
4. Preserve all disagreements and unverified claims; a human decision must not be rewritten as AI consensus.
5. **BLOCK** approval that requires a qualified independent review until that reviewer is actually engaged.

## 6. Record status

- [x] Sole-owner identity recorded and attested (PR #4 comment §1; EV-PM-02-02 HUMAN_ACCEPTED).
- [x] Five review functions mapped to this *one* owner.
- [x] Independence conflict disclosed; no independent specialist sign-off claimed.
- [x] Owner affirmed governance authority and its limits in an authenticated record (PR #4 comment §1).
- [x] Owner attested the conflict-of-interest statement and compensating controls (PR #4 comment §2–3; accepted as EV-PM-02-02 in PR #11 comment 7656844610).
- [ ] **PENDING OWNER:** Owner attests this exact roster revision (v0.2) as EV-PM-02-01 (section 7).
- [ ] **PENDING OWNER:** Owner confirms the Option A scope record ([PM-02_EV03_SCOPE_DECISION_v0.1.md](PM-02_EV03_SCOPE_DECISION_v0.1.md)).
- [ ] Per-function APPROVE decisions with version/hash recorded (EV-PM-02-03; F2–F4 need independent reviewers).
- [ ] Independent checks of evidence SHA-256 for EV-PM-02-01 and EV-PM-02-03.
- [ ] PM-02 finding-level closure decision by the owner.

## 7. Attestation required for EV-PM-02-01

The owner posts one comment personally from `sisovin`. It identifies:

1. This file's path, commit SHA, SHA-256 and byte count, recomputed by the owner from Git blob bytes.
2. Confirmation that sections 2, 3 and 3A are accurate, including "no substitute" and "no independent reviewer appointed".
3. Whether the Permission/SoD Matrix v0.2 section 5 is accepted, which closes the EV-PM-02-02 follow-up condition.
4. Decision: **ATTEST ROSTER v0.2 AS EVIDENCE FOR EV-PM-02-01 ONLY**, or REQUIRE CHANGES.

**PM-02:** OPEN. **EV-PM-02-01:** PREPARED (v0.2), attestation pending. **EV-PM-02-02:** HUMAN_ACCEPTED (follow-up condition pending owner acceptance of v0.2). **EV-PM-02-03:** PREPARED forms, no decisions. M0 NO-GO.
