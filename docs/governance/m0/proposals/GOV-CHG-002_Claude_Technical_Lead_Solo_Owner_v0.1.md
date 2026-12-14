# GOV-CHG-002 — Claude-Led Technical Operations under a Sole Human Owner (Proposal v0.1)

**សេចក្តីសង្ខេបខ្មែរ:** ឯកសារនេះស្នើផ្លាស់ប្តូរអ្នកដឹកនាំការងារបច្ចេកទេសពី ChatGPT ទៅ **Claude AI**។ លោក Chieng Sisovin នៅតែជាម្ចាស់គម្រោង និងជាអ្នកទទួលខុសត្រូវ/សម្រេចចុងក្រោយ។ ChatGPT Plus, Gemini Pro និង GitHub Copilot បំពេញតួនាទីប្រឹក្សា ផ្ទៀងផ្ទាត់ និងជួយអភិវឌ្ឍតាមការអនុញ្ញាត។ ការផ្លាស់ប្តូរនេះ **មិនមែនជាការលើកលែងការពិនិត្យដោយមនុស្សឯករាជ្យ** ដែលគម្រោងបានកំណត់រួចឡើយ។

| Document control | Value |
|---|---|
| ID | GOV-CHG-002 |
| Status | **PROPOSED / OWNER APPROVAL PENDING / NOT EFFECTIVE** |
| Prepared | 14 December 2026 (Asia/Phnom_Penh) |
| Owner / final human authority | Chieng Sisovin |
| Source of truth | AI-BOS Framework v1.0 + GOV-CHG-001 + GOV-DEC-001 + GOV-ERR-002 |
| Proposed consolidated source | AI-BOS Multi-AI Framework **v1.1 REVIEW CANDIDATE** |
| Related PM-02 evidence | PR #11 (merged, EV-PM-02-02 HUMAN_ACCEPTED); PR #12 (EV-PM-02-01 HUMAN_ACCEPTED in unmerged branch, EV-PM-02-03 PREPARED) |
| Gate | **PM-02 OPEN / M0 NO-GO / M1 NOT AUTHORIZED** |

## 1. Request and distinction between roles

**Owner request:** add Claude as the primary technical execution and coordination role alongside the sole owner, while recognizing the owner's ChatGPT Plus, Gemini Pro and GitHub Copilot access. This is NOT an assertion that subscriptions are connected or that Claude has human signatory responsibility.

**Normative rule:**
- **Human Project Owner: A/D.** Final accountability, priorities, budgets, exact-action authorizations, risk decisions within constraints, authenticated acceptance, and M0/M1 milestone gates.
- **Claude AI Technical Lead: R.** Execution responsibility for technical planning, task breakdown, engineering delivery, coordination, technical QA preparation and evidence compilation, only within an approved work packet.
- **ChatGPT Plus: C/V.** Governance, requirements, Khmer-first documentation, public-health/M&E source checks, adversarial QA review of Claude outputs and evidence quality.
- **Gemini Pro: C/V.** Research, competing architectural options, standards, counterargument and factual challenge with citations.
- **GitHub Copilot: R/C.** IDE-level coding and PR review suggestions; tests only if actually executed under authorized tools.

**AI responsibility does not equal legal, corporate, professional, fiduciary or independent human accountability.** Never count AI systems as five independent reviewers.

## 2. Claude Technical Lead — bounded duties

| Responsibility | Proposed deliverable | Must not claim/do |
|---|---|---|
| Technical coordination | Owner-approved milestone plan, dependencies, work packets, risk log | Change scope or start M1 without authorization |
| Engineering / architecture | Reviewed proposals, code diffs, ADRs, compatibility notes | Self-approve critical architecture or bypass AR-01 |
| Secure implementation | Threat-control suggestions, actual test logs, remediation plans | Claim an independent security audit or bypass SE-01 / SE-04 |
| QA and release readiness | Reproducible commands, regression evidence, open defect register | Invent test PASS, merge/deploy on standing permission |
| Multi-AI collaboration | Sanitized approved handoffs, ChatGPT/Gemini challenge records, Copilot review references | Claim live integration or unseen model output |
| Evidence and reporting | Exact file/commit SHA-256, source links, decision requests | Forge human sign-off, silently alter prior evidence |
| Escalation | BLOCKED report with cause, recommended owner action, unresolved risks | Turn technical recommendation into governance approval |

Claude may operate through the website or Claude Code when available and **specifically authorized**. Mere product availability is not execution permission.

## 3. RACI and work handoff

| Decision/workstream | Owner | Claude | ChatGPT Plus | Gemini Pro | GitHub Copilot |
|---|---|---|---|---|---|
| Vision, requirements, change approval | **A/D** | R proposal | C / challenge | C | C |
| Implement code, plan milestone tasks | **A** | **R lead** | QA review | Research | Coding assistant |
| Architecture and tenant isolation | **A/D** | **R design** | Security/governance challenger | Alternatives challenger | Code support |
| Security/privacy risks | **A/D constrained by policy** | **R analysis** | Threat challenge | External references | Static/code checks |
| Health/NGO/M&E indicators | **A/D for definitions** | **R deterministic tools** | **R source/indicator QA** | Source challenge | Implementation support |
| Khmer UX | **A/D** | **R UI implementation** | **R terminology QA** | Language challenge | UI code support |
| PR merge, provider spend, deployment, secrets, patient data egress | **A/D only + separate exact permission** | NO authority | NO authority | NO authority | NO authority |
| PM-02, M0, M1 sign-off | **A/D only after existing criteria** | Evidence preparation only | Review only | Review only | Review only |

Legend: A accountable human, D sole human decision maker, R assigned execution/production role, C consult, V technical independent **procedure/perspective**, not independent professional human audit.

## 4. Authority, safety and data controls retained

All Framework v1.0 L0–L3 authority classes, approved risk boundaries, provider redaction rules, anti-hallucination safeguards, exact action and SHA-256 binding, cost limits, revocation, immutable evidence and UNCERTAIN crash reconciliation remain binding.

1. Claude may propose, prepare and work only within actual owner-approved scope, tools, data and branch; **not** approve its own work.
2. Claude-produced output must receive a separate challenge where appropriate; AI consensus never supplies a second human signature.
3. Provider-to-provider manual handoff is data egress. For M0.2, do not transmit RESTRICTED information or unapproved confidential records.
4. Use the **existing canonical Work Packet v1.0.1** with all 20 mandatory named properties, without schema relaxation; child packets may be used for actual Gemini/ChatGPT/Copilot work.
5. Source, destination, payload, branch, commit, data classification, cost, expiry and human decision must be bound before L2/L3 execution.
6. No secret, production, user-identifiable health record, cross-tenant or financial data is newly authorized.
7. Independently qualified human assurance remains REQUIRED where existing decisions establish it (currently F2, F3 and F4). Claude and the other systems do not waive this condition.

## 5. Subscription and connection inventory (not verified as API access)

| User-reported product | Work role | Connection/API status for this proposal |
|---|---|---|
| ChatGPT Plus | Governance, M&E, source/QA challenger | Subscription user-reported; API access/billing/automation **NOT VERIFIED** |
| Gemini Pro | Research and challenge | User label/product user-reported; exact product entitlement and API **NOT VERIFIED** |
| GitHub Copilot | IDE/code/PR assistance | User-reported; agent/repository operation rights **NOT VERIFIED** |
| Claude AI | **Primary AI Technical Lead** | Claude subscription tier, Claude Code capabilities, connection scope and API **NOT VERIFIED** |

Do not use the subscription names to infer actual provider integrations, combined usage credits or automated handoffs.

## 6. Existing project obligations NOT amended

- **Existing approved Framework v1.0** and **GOV-CHG-001** remain historically intact; this proposal is a prospective v1.1 amendment only.
- **EV-PM-02-01:** HUMAN_ACCEPTED in PR #12 evidence branch; PR #12 currently OPEN / not merged; Matrix v0.2 effective date owner choice still unrecorded.
- **EV-PM-02-02:** HUMAN_ACCEPTED, PR #11 merged; source attribution remains bound to original accepted hashes.
- **EV-PM-02-03:** PREPARED (F1–F5 decision forms unsigned). Owner-selected **Option A** still requires all five function-specific APPROVE decisions bound to final versions and hashes.
- **F2–F4:** Existing requirement for qualified independent reviewers remains outstanding and cannot be silently replaced with AI opinions or owner self-review.
- Other blockers AR-01, SE-01, SE-04, DO-01 and KH-01, all RC2 acceptance checks, 25 findings and M0-AC-020 remain governed by their own evidence.
- **PM-02 OPEN / M0 NO-GO / M1 NOT AUTHORIZED.** No deployment, PR merge or sensitive provider egress authorization is granted by this proposal.

## 7. Adoption and verification sequence

1. Owner reviews the **exact GOV-CHG-002 and v1.1 file contents**, SHA-256 and PR commit.
2. Challenge the new roles using ChatGPT/Gemini/Copilot output only when actually invoked; log disagreements and scope.
3. Inspect work-packet compatibility and preserve the original 20-field v1.0.1 schema.
4. Record approved role assignments without approving unrelated F1–F5 decisions.
5. Obtain an **authenticated owner decision** attached to the specific PR and immutable commit. It must say APPROVE AS WORKING POLICY, REQUEST CHANGES or REJECT, plus limits and effective date.
6. Only after owner authorization and PR review may the owner separately authorize a merge. Even after merge, milestone gates and F2–F4 independent assurance remain intact.

**Acceptance checks:** proposed file paths exist; source v1.0 and historical amendments unchanged; manifest inventories and hashes match Git blobs; no AI human-signature claim; ChatGPT/Gemini/Copilot are clearly ancillary; Claude's R differs from human A/D; all unchanged risk and approval gates explicitly retained; decision is NOT APPROVED until authenticated.

## 8. Proposed Owner Decision (UNSIGNED)

- [ ] **APPROVE GOV-CHG-002 and Framework v1.1 as a working technical collaboration policy**, keeping all non-waivable safeguards.
- [ ] REQUEST CHANGES (specify exact changes).
- [ ] REJECT.

**Reviewed PR / commit:** PENDING OWNER  
**GOV-CHG-002 SHA-256 and v1.1 SHA-256:** PENDING EXACT ARTIFACT REVIEW  
**Human reviewer and disclosure:** PENDING; sole-owner self-review must be stated  
**Effective date/time (Asia/Phnom_Penh):** PENDING OWNER  
**Actual accountable owner decision URL:** PENDING  
**Restrictions or disagreement notes:** PENDING  
**M0 gate decision:** UNCHANGED, NO-GO.

**This entire amendment is an AI-drafted proposal, not an approved governance waiver, human signature, deployment approval, or independent assurance report.**

