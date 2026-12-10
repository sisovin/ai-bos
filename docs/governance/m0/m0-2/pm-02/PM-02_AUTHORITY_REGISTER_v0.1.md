# PM-02 — Single-Human-Owner Authority & Review-Function Register v0.1

**Issue:** PM-02 — BLOCKER | **M0.2 parent:** [Issue #2](https://github.com/sisovin/ai-bos/issues/2)  
**Prepared:** 2026-12-10 | **State:** CANDIDATE EVIDENCE / HUMAN ATTESTATION PENDING  
**Milestone decision:** M0 NO-GO | M1 NOT AUTHORIZED

## 1. Source-derived obligations

- RC2 `07-TRACEABILITY-REVIEW-APPROVAL.md` OD-012: name accountable reviewers and approval authority.
- RC2 `09-ISSUE-REGISTER.csv`: PM-02 is a BLOCKER, remains OPEN, with human reviewer decision PENDING.
- RC2 `10-HUMAN-SIGNOFF-FORM.md`: five distinct reviewer-function decisions are required and currently blank.
- Existing `evidence-management/templates/PM-02-CLOSURE-TEMPLATE.md`: `EV-PM-02-01` roster, `EV-PM-02-02` authority/conflict matrix, `EV-PM-02-03` individual version/hash-bound human decisions.
- Owner-adopted [GOV-DEC-001](../../proposals/GOV-DEC-001_Owner_Adoption_Record.md) and [GOV-CHG-001](../../proposals/GOV-CHG-001_Single-Owner_AI-Assisted_Review_Amendment_v1.0.md): five *review functions*, **one human**; no assertion of five independent people.

## 2. Named human authority (confirmed vs unverified)

| Field | Record | Assurance |
|---|---|---|
| Human Project Owner | លោក ជឿង ស៊ីសូវិន (Chieng Sisovin) | Explicit owner declaration in ChatGPT and associated GitHub PR #3 owner comment |
| Professional background | Public Health and AI | Self-declared; no external credential verification performed |
| GitHub reviewing login | `sisovin` | GitHub comment by that login on PR #3; legal identity binding is **not independently verified** |
| Accountable project authority | Scope, decision-making, permission grants, approval/denial, final gate | Working policy adopted; exact signed PM-02 delegation/authority matrix **pending** |
| Other humans appointed | None | User explicitly confirmed sole-human project |
| Deputy/substitute | None designated | Vacancy; owner unavailable => approvals stop, no AI substitution |
| Independent specialist approval | None verified | NOT AVAILABLE; qualified assurance remains blocked where necessary |
| Conflict declaration | Single-owner self-review presents structural independence conflict | Declared here; owner conflict attestation and compensating review controls **pending** |

This is a preparation-time record, **not** a signed reviewer appointment or finding closure.

## 3. Five separate review-function responsibilities

| Function ID | Review perspective | Sole human decision authority | AI-assisted contributors (not appointed humans) | Approval status |
|---|---|---|---|---|
| F1 | Product / Project Management | Chieng Sisovin | ChatGPT planning, Gemini challenge | PENDING evidence for `M0-AC-014` |
| F2 | Architecture / ADR / tenant isolation | Chieng Sisovin | ChatGPT analysis, Claude challenge, Gemini alternative | PENDING `M0-AC-015`; qualified review if material uncertainty |
| F3 | Security / Privacy / risk | Chieng Sisovin | Claude/ChatGPT threat challenge, Gemini research | PENDING `M0-AC-016`; no independent security/privacy sign-off |
| F4 | Healthcare & NGO / Monitoring & Evaluation | Chieng Sisovin | ChatGPT reconciliation, Gemini challenge | PENDING `M0-AC-017`; independent golden-reference evidence required |
| F5 | Khmer Localization / UX | Chieng Sisovin | ChatGPT/Gemini terminology review, structured UAT | PENDING `M0-AC-018`; actual Khmer UI evidence required |

The table identifies **five functions**, not five qualified and independent people. AI names are **proposed tasks**, not a claim that Gemini, Claude or Copilot was invoked in this workstream.

## 4. Owner authority boundaries

**Permitted as owner-controlled review work:** select requirements, prepare source-backed drafts, assign AI analysis under approved work packets, request independent critique, open GitHub issues/PRs, approve or reject exact reviewed changes, schedule review, preserve evidence.

**Requires separate explicit action-specific authorization:** PR merge, deployment, provider API spending, secrets, protected data access, destructive/production actions, external publications, any action that changes live systems.

**Cannot be presumed from project ownership alone:** independence of specialist review, legal/regulatory compliance, risk resolution, executed tests, signed architecture/security acceptance, any `M0-AC` PASS, final M0 GO or M1 start.

## 5. Structural independence and escalation

The owner also authors and assesses parts of the design, making **self-review unavoidable**. Compensating measures can detect errors but cannot create independent human assurance:
1. Record all AI sources and model runs *only when actually executed*.
2. Require at least one dissent-oriented second-model analysis for material architecture/privacy/security choices when it is available and separately authorized.
3. Verify exact document/commit hashes and execute deterministic negative/positive tests where applicable.
4. Preserve all disagreements and unverified claims; human decision must not be rewritten as AI consensus.
5. **BLOCK** approval that requires a qualified independent review until that reviewer is actually engaged, or formally record the outstanding requirement without waiving critical controls.

## 6. Record status and missing owner attestations

- [x] Sole-owner identity recorded from the owner's explicit statement.
- [x] Five review functions mapped to this *one* owner.
- [x] Independence conflict disclosed; no independent specialist sign-off claimed.
- [ ] Owner affirms exact governance authority and its legal/project limits in an authenticated record.
- [ ] Owner attests conflict-of-interest statement and approves any compensating-control exception explicitly.
- [ ] Per-function signed/attested document decisions with version/hash recorded.
- [ ] Independent checks of actual evidence SHA-256 and closure decision completed.
- [ ] PM-02 reviewer (authorized human) records finding-specific decision.

**PM-02:** OPEN / PARTIAL CANDIDATE RECORD. **EV-PM-02-01:** DRAFT. **EV-PM-02-02:** DRAFT. **EV-PM-02-03:** MISSING. M0 NO-GO.
