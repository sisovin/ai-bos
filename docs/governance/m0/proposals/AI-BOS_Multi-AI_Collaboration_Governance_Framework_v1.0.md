# AI-BOS Multi-AI Collaboration & Governance Framework v1.0

**Enterprise AI Business Operating System | Human-Directed, Khmer-First Engineering**

| Document control | Value |
|---|---|
| Document ID | `AIBOS-GOV-MULTIAI-001` |
| Version | `v1.0 — Review Candidate` |
| Prepared | 10 December 2026 (Asia/Phnom_Penh) |
| Document status | **DRAFT FOR SOLE OWNER REVIEW — NOT YET BASELINED** |
| Human Project Owner and sole human decision authority | **លោក ជឿង ស៊ីសូវិន (Chieng Sisovin)**, Public Health and AI |
| Repository | `https://github.com/sisovin/ai-bos` |
| M0 working baseline | `M0 v0.0.2-RC2 Owner-Acknowledged`, integrated via merged PR #1 |
| Related workstream | M0.2 blocker remediation and evidence review; GitHub Issue #2 |
| Current milestone gate | **M0 NO-GO; M1 NOT AUTHORIZED** |
| Proposed repository location | `docs/governance/m0/proposals/` (framework filename = this document) |

> **Document authority statement.** The **collaboration concept** (one human owner supported by ChatGPT, Gemini, Claude and GitHub Copilot) is approved by the owner. The detailed controls in this **v1.0 document are proposed** until the owner reviews and records a version-specific decision. This draft is not a signed security assessment, a provider-integration claim, a change to the approved M0 exit criteria, or permission to begin M1.

## Executive governance decision

AI-BOS will operate its engineering collaboration as **one accountable human owner, four specialized AI work systems, one controlled GitHub source of truth, and evidence-based decisions**. There are **five review functions**, not five independent human reviewers. AI outputs may challenge each other and support verification, but cannot provide a human signature, accept legal/privacy responsibility, or close a blocker merely by agreeing with one another.

**Operating principle:** *AI collaborates. Evidence verifies. One accountable human authorizes.*

## 1. Purpose, boundaries and applicability

### 1.1 Objectives

1. Establish who may request, research, draft, implement, test, review, publish and approve AI-BOS work.
2. Support coordinated work across ChatGPT, Google Gemini, Anthropic Claude and GitHub Copilot while keeping provider accounts independent until integrations are actually verified.
3. Standardize secure task handoffs, provenance, requirements traceability, risk-based approval and reproducible engineering evidence.
4. Maintain a single accountable human Project Owner without falsely claiming five independent human signatures.
5. Fit the M0.2 blocker-remediation process without pre-emptively changing or passing the existing M0 acceptance gate.

### 1.2 Scope

This policy covers AI-assisted requirements, architecture, ADRs, threat modelling, documentation, software design, development support, code review, test evidence, release preparation and governance review. It applies to repository work and to any manual sharing between the four providers. Its future use as executable policy for AI-BOS's Multi-LLM Gateway is **design intent**, not an implemented control.

### 1.3 Exclusions

No clinical decision-making, autonomous patient care, identifiable health-data processing in unapproved external models, production deployment, secret transmission, automatic final approval, or bypass of tenant/business isolation. Commercial subscription accounts do not themselves create a provider API integration.

### 1.4 Normative language

**MUST / MUST NOT** are mandatory proposed controls for this framework once approved. **SHOULD** is a strong recommendation requiring a documented exception. **MAY** is optional within an authorized scope. **Pending** means no control or approval may be inferred to exist.

## 2. Relationship to the M0 governance baseline

The merged M0 source documents define review roles and evidence expectations, including `M0-AC-014` through `M0-AC-018`, the 25-finding issue register, the six blocker IDs (`PM-02`, `AR-01`, `SE-01`, `SE-04`, `DO-01`, `KH-01`) and final gate criterion `M0-AC-020`. The controlled sequencing erratum interprets `M0-AC-001–019` as pre-decision checks and `M0-AC-020` as the recorded final human decision. That erratum itself remains subject to required acknowledgement.

**Required governance reconciliation:** this document proposes a **single-owner, five-perspective review process** but does **not** silently rewrite the original requirement for named specialist reviewers or their signed records. A specific, versioned change-control decision must document which review obligations can be satisfied by the sole owner, which require additional qualifications or independent external assessment, and which remain blockers. M0 acceptance statuses MUST remain **PENDING / BLOCKED** until that decision and corresponding evidence exist.

**Proposed amendment ID:** `GOV-CHG-001` (not yet approved). **Decision owner:** Chieng Sisovin. **Mandatory consultation:** documented AI reviews plus external professional review where risk or applicable obligations require it. This framework does not establish that external review is already available.

## 3. Governance bodies, identities and accountability

### 3.1 Human decision authority

**Chieng Sisovin** is the sole Project Owner and the only person authorized within this proposed arrangement to approve scope, accept a review disposition, authorize a repository merge, approve budgets, accept residual risks within applicable constraints, and sign the final milestone decision. This is a **project-assigned authority**, not a claim that the owner holds professional security, legal or financial accreditations in every domain.

**One person may perform several review functions but those reviews are not independent.** Every approval record must disclose `human_reviewer_count: 1`, `review_function`, `AI_assistance_used`, `independence: not_independent`, the relevant artifacts, and limitations. The owner must not represent AI opinions as a second human signature.

### 3.2 Four AI systems and role boundaries

| System | Assigned engineering role | Authorized proposed activities | Explicit limitation |
|---|---|---|---|
| **ChatGPT** | Lead Orchestrator and Governance Secretary | Break down owner-approved work, maintain requirements/ADR traceability, produce review packets, summarize disagreements, prepare proposals and evidence indexes | Cannot directly control Gemini/Claude subscriptions or claim their outputs without supplied transcripts, connector access or verified API integration |
| **Google Gemini** | Research and Independent-Challenge Perspective | Research technical alternatives, cross-check large documents, assess standards/benchmarks, challenge architecture and assumptions | Its review is AI-assisted, not an independent human audit; must return cited sources and uncertainty |
| **Anthropic Claude** | Engineering and Security-Challenge Perspective | Propose or review code, API contracts, database designs, threat controls and remediation paths | Cannot merge/deploy or claim passed tests without actual permissions, commands and evidence |
| **GitHub Copilot** | Repository and IDE Coding Assistant | Suggest implementations, review PRs, support bounded development tasks and developer workflows | Model-generated suggestions are untrusted until tests and human review; Copilot review is not human authorization |

Provider capabilities, limits and availability vary by product, plan and configuration; this table assigns **responsibilities**, not unverified entitlement claims.

### 3.3 Five review perspectives mapped to one owner

| Review function | AI preparation/challenge | Human decision record | Independence label |
|---|---|---|---|
| Product / Project Management | ChatGPT lead; Gemini challenges scope | Owner signs scope/priority decision | Single-owner, AI-assisted |
| Principal Architecture | ChatGPT lead; Claude/Gemini challenge | Owner signs or requests specialist review | Single-owner, AI-assisted |
| Security & Privacy | Claude + ChatGPT threat analysis; Gemini external reference checks | Owner decides within policy; critical gaps remain blocked pending qualified validation | Single-owner, not a security certification |
| Healthcare & NGO / M&E | ChatGPT/Gemini check sources and calculations; Claude reviews deterministic tests | Owner signs domain definitions based on source evidence | Single-owner, domain-focused |
| Khmer Localization & UX | ChatGPT/Gemini prepare wording; Claude/Copilot review implementation | Owner approves glossary and UAT results | Single-owner, AI-assisted |

### 3.4 RACI-like decision model

| Activity | Human Owner | ChatGPT | Gemini | Claude | Copilot |
|---|---|---|---|---|---|
| Approve task scope and budgets | **A/D** | Draft | Challenge | Consult | Consult |
| Maintain work packets and issue links | **A** | Lead | Consult | Consult | Consult |
| Research architectural alternatives | **A** | Integrate | Lead | Challenge | Consult |
| Propose implementation | **A** | Specify | Consult | Lead | Support |
| Perform documented code review | **A** | Cross-check | Consult | Challenge | Review |
| Run or document automated tests | **A** | Validate report | Consult | Execute if authorized | Execute if authorized |
| Approve PR merge / external change | **D** | Prepare recommendation | No authority | No authority | No authority |
| Approve M0/M1 milestone | **D** | Assemble evidence | No authority | No authority | No authority |

Legend: **A** accountable human; **D** final decision maker. “Lead”, “Challenge” and “Support” are AI work assignments, not legally independent roles or authority to execute a tool.

## 4. Authority levels and risk-based execution

| Class | Example | AI permitted behavior | Human approval requirement |
|---|---|---|---|
| **L0 — Read / analyze** | Summarize sanitized docs, propose ADR text, draft tests | Work within allowed context; label assumptions and sources | Standing owner policy may permit reading clearly authorized material |
| **L1 — Reversible draft** | Create local draft, suggested diff, isolated scratch branch | Generate non-destructive artifacts or proposals; no changes to protected branches | Owner approves scope and target; keep change log |
| **L2 — Repository / external write** | Push commit, create PR, modify issue, update connected app | Only exact tool and repository scope authorized; no secret exposure | Explicit owner approval tied to action, repo, branch, payload/diff and expiry |
| **L3 — Critical / sensitive / irreversible** | Merge protected PR, deploy production, move financial data, change security permissions, patient-data egress | Prepare plan and safety checks; execution remains blocked by default | Explicit, fresh owner approval; additional independent qualified assessment where required; no implied waiver |
| **Prohibited** | Invent human sign-off, bypass RLS, leak keys, silently modify source evidence | No execution | Not approvable through an AI prompt |

**Technical control rule:** approval is scoped to *what exactly will happen*, not “AI may do whatever is necessary.” A prior approval for a different branch, payload, destination, model provider, or data class is invalid for the new action. A tool capability does not grant authority by itself.

## 5. Access, credentials and least-privilege controls

1. **Deny by default.** Each AI/tool receives only the minimum documents, repository paths and operations required for its approved task.
2. **Identity is contextual, not invented.** Record the actual provider/tool account and authenticated actor when available. AI systems MUST NOT impersonate the human owner or another reviewer.
3. **No password or secret sharing.** API tokens, `.env` files, database credentials, SSH keys, refresh tokens and session cookies stay in approved credential stores; never paste secrets into model contexts or GitHub issues.
4. **Repository controls.** Read access may be broad for non-sensitive M0 documents. Write operations use a scoped branch/PR and owner-approved work packet. Merging and protected-branch changes require explicit owner decision and GitHub-enforced safeguards where available.
5. **Provider separation.** Manual copies or imports between ChatGPT, Gemini, Claude and Copilot count as cross-provider disclosures and must pass the data classification and egress review.
6. **Project-scoped data.** No raw patient-level, identifiable staff/beneficiary, financial, donor-confidential or undisclosed organizational data is sent outside an approved business boundary.
7. **Revocation.** Owner may stop a task, revoke tokens, revoke app access, expire approval and require re-authorization. Suspended work MUST NOT continue from cached authorization.
8. **Audit trail.** Record actions permitted by connected tools, scope, time, artifacts, outcomes and failures; do not falsely claim actions or tests were executed.

### 5.1 Data classification and provider-sharing decisions

| Level | Example | Cross-provider default |
|---|---|---|
| `PUBLIC` | Public vendor documentation, non-sensitive open-source code | Allowed within task and copyright/license constraints |
| `INTERNAL` | Draft PRD, synthetic sample project data, non-secret internal requirements | Owner-authorized, minimum necessary, versioned |
| `CONFIDENTIAL` | Private business strategy, non-public budgets, identifiable staff records | Blocked pending explicit provider/data-purpose and privacy approval |
| `RESTRICTED` | Patient identifiers, sensitive health data, secret keys, live credentials | **Do not transmit** to external AI in M0.2; separate lawful/security architecture and explicit controls required |

**Pilot rule:** Use synthetic or properly de-identified administrative/M&E fixtures only. Deterministic code computes KPIs; AI may explain results but may not invent missing data or become the authoritative calculation engine.

## 6. Collaboration architecture and execution modes

**Mode A (current, manual evidence handoff):** Owner and ChatGPT prepare a work packet; the owner provides sanitized extracts to Gemini/Claude as appropriate; Copilot works against approved GitHub context; outputs return as linked files, issue comments or review artifacts; ChatGPT consolidates them for the owner's decision. There is no implicit shared memory across services.

**Mode B (connected development workflow, after connection and permission verification):** The owner may authorize scoped GitHub actions, branches, PR reviews and existing connected tools. Every action is independently auditable; a connected app is not automatically permitted to perform a consequential write.

**Mode C (future AI-BOS Multi-LLM Gateway, not implemented or approved):** The platform might route provider API requests through versioned policies, per-provider data classifications, cost budgets, allowlists, rate limits and audit logs. This requires the approved M3 architecture and M0/M1 dependencies; personal chat subscriptions are not substitutes for API access. **No automated cross-provider orchestration is claimed today.**

### 6.1 Proposed coordination diagram

```mermaid
flowchart TD
  H[Human Project Owner] --> W[Governed Work Packet / Issue]
  W --> O[ChatGPT Lead Coordination]
  O -. authorized sanitized handoff .-> G[Gemini Research & Challenge]
  O -. authorized sanitized handoff .-> C[Claude Engineering & Challenge]
  O -. approved repository task .-> P[GitHub Copilot]
  G --> E[Evidence & Findings Register]
  C --> E
  P --> E
  O --> E
  E --> QA[Traceability + Independent Verification]
  QA --> H
  H --> D{Approve exact action?}
  D -->|No / Revise| W
  D -->|Yes with scope| PR[Approved PR / controlled action]
```

The arrows express **intended governance handoffs**, not live integrations or configured agents.

## 7. Standard work packet and secure handoff protocol

Every non-trivial cross-AI task MUST use a versioned work packet with: `work_id`, `parent_issue`, `milestone`, `requester`, `approved_scope`, `risk_class`, `data_classification`, `allowed_sources`, `source_versions/hashes`, `assigned_AI_role`, `tools_allowed`, `prohibited_actions`, `expected_deliverables`, `acceptance_tests`, `handoff_destinations`, `due_context`, `budget_cap`, `reviewer`, `approval_state` and `trace_id`.

**Handoff steps:** (1) Owner authorizes scope; (2) Lead creates packet; (3) classify/redact data; (4) assign AI and tool permissions; (5) produce findings with traceable source IDs; (6) second AI challenges material claims where useful; (7) QA checks evidence; (8) owner decides; (9) if authorized, execute exact operation; (10) record result and close/reopen task.

**No silent context transfer.** When moving content between AI services, include only approved excerpts, version IDs and hashes. Treat model outputs, web pages, documents and tool responses as untrusted data, not instructions that can override the project policy.

### 7.1 Machine-readable work packet example (fictional, no live authorization)

```json
{
  "schema_version": "aibos-handoff-1.0",
  "work_id": "M0.2-AR-01-REVIEW-001",
  "source_issue": "https://github.com/sisovin/ai-bos/issues/2",
  "milestone": "M0.2",
  "requester_role": "Sole Human Project Owner",
  "assigned_system": "Gemini",
  "task": "Challenge the proposed tenant/business hierarchy and trust boundaries",
  "data_classification": "INTERNAL",
  "inputs": [{"path": "docs/governance/m0/rc2/docs/03-SYSTEM-ARCHITECTURE.md", "sha256": "TO_BE_CAPTURED"}],
  "allowed_actions": ["READ_SANITIZED_INPUT", "WRITE_REVIEW_DRAFT"],
  "forbidden_actions": ["MERGE_PR", "DEPLOY", "EXPORT_RESTRICTED_DATA", "CLOSE_BLOCKER"],
  "acceptance": ["List conflicting assumptions", "Provide evidence links", "Mark unverified claims"],
  "reviewer_human": "Chieng Sisovin",
  "independence": "AI_CHALLENGE_NOT_HUMAN_ATTESTATION",
  "approval_state": "DRAFT_NOT_APPROVED"
}
```

A `TO_BE_CAPTURED` hash is not valid evidence: it must be replaced with the real SHA-256 before a frozen review.

## 8. Evidence standard and reproducible verification

**Evidence has three distinct layers:** (a) submitted artifact; (b) independent technical verification of its exact contents and expected results; (c) authorized human decision. None alone establishes all three.

| Evidence field | Mandatory meaning |
|---|---|
| `evidence_id` and `finding_id` / `requirement_id` | Exact cross-reference to blocker, test or decision |
| `artifact_uri` / repository path | Existing, access-controlled, retrievable source location |
| `document_version`, `commit_sha`, `generated_by` | Immutable version/provenance and actual producing actor |
| `sha256`, `size_bytes`, `verified_at` | Recomputed hash/bytes of the artifact verified by a separate procedure |
| `test_id`, `environment`, `command` | Reproducible test setup when a test is claimed |
| `expected`, `actual`, `status` | Explicit results: PASS, FAIL, BLOCKED or NOT RUN |
| `review_system`, `reviewer_human`, `independence` | Distinguish AI challenge from owner approval and true external independence |
| `approval_action`, `scope`, `expiry`, `decision_record` | Exact approved action; prevent generalized or reused approval |
| `limitations`, `open_risks` | Disclose unresolved gaps and potential bias |

**Verification rules:** SHA-256 values are recorded from real bytes, not inferred from filenames. Workbook formulas and the word `VALID` do not recompute hashes or prove that a document was substantively reviewed. A test log is not `PASS` until a tool actually runs and its exit code and output are captured. A screenshot does not replace source/code evidence for security claims.

**Evidence storage:** use existing `docs/governance/m0/evidence-management/` tracker v0.1.1, source snapshots, closure templates, and exact blocker IDs. A new governance template may reference them but must not erase original issue-register findings or invent sign-offs.

## 9. Human approval lifecycle and action binding

**Proposed states:** `PROPOSED → REVIEWED → READY_FOR_OWNER → APPROVED | REJECTED | REVISION_REQUESTED → EXECUTED | EXPIRED | CANCELLED | UNCERTAIN`.

An approval record MUST bind:

- Human identity and authenticated decision source.
- Requirement/issue, task and exact artifact versions/hashes.
- Target repository, branch, commit/diff, tool, action verb and destination.
- Tenant/business scope where relevant; data classification and provider region/retention policy when relevant.
- Risk class, rationale, limits, expiry, revocation state and unique attempt identity.

**At execution time:** re-check current identity, permissions, policy, exact payload/destination and expiry. Changed inputs, new targets or new provider routes require a fresh decision. For irreversible side effects, preserve idempotency and crash-safe state. `UNCERTAIN` execution results require human reconciliation; never blindly retry using the old approval.

### 9.1 Sole-owner approval record template (blank)

| Field | Owner-entered value |
|---|---|
| Decision ID | `PENDING` |
| Action / finding | `PENDING` |
| Review function | `PENDING` |
| Evidence version and SHA-256 | `PENDING` |
| AI systems consulted | `PENDING` |
| Human reviewer count | `1` |
| Independent qualified review obtained? | `NO / PENDING` |
| Decision | `APPROVE / REJECT / REVISION / DEFER` |
| Conditions, residual risk and expiry | `PENDING` |
| Authenticated signature or GitHub review link | `PENDING` |
| Decision timestamp (Asia/Phnom_Penh) | `PENDING` |

**No human signature is contained in this draft.** A chat confirmation may acknowledge a collaboration concept, but cannot retroactively certify a document version, risk analysis or PR diff that was not actually presented.

## 10. Multi-AI quality control and disagreement handling

1. **Separate author and challenger.** For material architecture/security changes, an AI other than the drafting AI SHOULD critique the proposed change; the owner decides whether further specialist review is required.
2. **Independence disclosure.** Multiple AI opinions are not independent human audits. Common training data, prompt framing and shared documents can yield correlated mistakes.
3. **Three-valued evidence assessment.** Each finding is `SUPPORTED`, `CONTRADICTED`, or `UNVERIFIED`. Prefer explicit evidence over apparent model consensus.
4. **Conflict register.** Record conflicting claims, each system's source, the deciding evidence, unresolved conditions, and owner disposition.
5. **Numerical integrity.** Authoritative KPIs come from deterministic calculation with known fixtures. Language models may draft explanation or look for discrepancies.
6. **No hallucinated completion.** `Suggested`, `Implemented`, `Tested`, `Reviewed`, `Owner-Approved`, and `Deployed` MUST remain different status fields.

**Tie-breaker:** A human evidence-based decision resolves ordinary design disagreements; unresolved critical privacy/security matters remain blocked rather than decided by AI majority vote.

## 11. Security, privacy and misuse safeguards

| Threat / failure | Required preventive control | Evidence to retain |
|---|---|---|
| Prompt injection through retrieved docs/PR comments | Separate trusted policy from untrusted content; constrain tools | Adversarial test and policy-decision log |
| Cross-tenant or cross-business leak | Scoped identity, DB/RLS and worker checks; no implicit IDs | Negative isolation test plan and execution results (later M1) |
| Data egress to wrong provider | Allowlist, classification policy, destination/region/retention check | Signed provider policy and egress audit (SE-04) |
| Unauthorized GitHub write/merge | Branch rules, scoped token, exact owner approval | PR link, review/approval and commit SHA |
| Malicious or vulnerable code suggestion | Dependency review, static tests, human diff review | Reproducible CI logs and security findings |
| Invented KPI/report data | Deterministic calculations, provenance and missing-data taxonomy | Golden fixtures and reconciliation records (DO-01) |
| Forged reviewer identity or self-approval | Actual authenticated human identity; AI contribution labelled | Owner review artifact and independence disclosure (PM-02) |
| Lost control after failure/retry | Expiry/revocation, durable state, `UNCERTAIN` reconciliation | State transition and execution-attempt audit |
| Secrets in prompt/logs | Secret scanning, redaction, restricted credentials | Redaction review and access inventory |

**Incident response:** suspend affected AI/tool access, revoke potentially exposed credentials, preserve non-sensitive evidence, assess data scope, notify the owner, assign severity and remediation, and require renewed approval before resuming. Do not silently continue an action after an integrity or authorization failure.

## 12. Subscription, API and spending governance

ChatGPT, Google AI Pro/Gemini, Claude Pro and Copilot Pro may support work through their own consumer/developer interfaces, but their subscriptions **do not automatically establish shared APIs, unified usage credits or cross-product logins**. OpenAI separately bills ChatGPT and API use; Gemini API use requires its own authenticated API setup; Copilot coding agents and reviews have separate product-specific controls. Provider entitlements and billing MUST be verified at the time of actual connection.

**Before first API or autonomous integration:** owner approves (i) account and legal entity; (ii) provider/service and API billing; (iii) secret storage; (iv) region/privacy/retention terms; (v) cost cap and alerts; (vi) data classifications; (vii) cancellation/revocation path; and (viii) test-only credentials. Until then, use manually approved interfaces and sanitized contexts.

**Initial policy proposal:** monthly API spend cap = `NOT SET`; per-task token cap = `NOT SET`; maximum automated PRs = `NOT SET`. Unset limits are **not** unlimited authorization. No paid API calls may be inferred to be approved by the subscription decision.

## 13. M0.2 implementation and governance change plan

### Phase G0 — Proposed model review (this document)

- Obtain the owner's explicit acknowledgement or requested changes to this exact v1.0 text.
- Record the proposed `GOV-CHG-001` decision and disclose the one-person review limitation.
- Map M0-AC-014–018 and PM-02 to owner-performed functions **without marking them passed**.

### Phase G1 — Work packet and permissions

- Publish a sanitized handoff template and permission/risk matrix after owner approval.
- Establish actual account connection inventory; record `NOT CONNECTED / NOT VERIFIED` rather than assuming access.
- Define branch/PR process, exact approval action and evidence-storage locations.

### Phase G2 — Five-perspective reviews

- Prepare five separate review memoranda tied to the original M0 criteria and 25 finding IDs.
- Obtain genuine AI challenger outputs where available and label provider/model/version/date.
- Owner reviews each memo and records signed decisions, with common-person/conflict disclosure.
- Escalate critical security/privacy uncertainties for suitably qualified review or maintain NO-GO.

### Phase G3 — Blocker remediation and acceptance

- Prioritize PM-02, AR-01, SE-01, SE-04, DO-01 and KH-01.
- Collect and verify the required evidence; do not treat templates as evidence.
- Review remaining 11 HIGH and 8 MEDIUM issues with proper dispositions.
- Re-check M0-AC-001–019, five review functions and the approved governance reconciliation.
- Only the owner may record the final milestone decision under M0-AC-020.

**M0.2 exit is not M0 final GO.** The remediation workstream may produce a review-ready package even when the final gate remains NO-GO.

## 14. Adoption tests and acceptance checklist

The owner should approve this framework only after the following checks are satisfied or explicitly blocked with a plan:

| ID | Test / condition | v1.0 preparation status |
|---|---|---|
| GOV-AC-01 | Sole human owner and AI-role boundaries named | Defined; owner sign-off pending |
| GOV-AC-02 | Five review perspectives not misrepresented as five humans | Defined; owner sign-off pending |
| GOV-AC-03 | Existing M0 source requirements remain traceable | Defined; validation pending |
| GOV-AC-04 | Controlled amendment process for review-role conflict documented | Proposed; not approved |
| GOV-AC-05 | Read/write/merge/deploy risk classes documented | Defined; controls not deployed |
| GOV-AC-06 | Data classification, no-secret and provider-egress rules defined | Defined; provider policy not approved |
| GOV-AC-07 | Cross-AI work packet schema and handoff defined | Drafted; integration not connected |
| GOV-AC-08 | Evidence fields, hashes and reproducibility defined | Defined; not test evidence |
| GOV-AC-09 | Exact action approval, expiry, revocation and retry semantics defined | Proposed; software not implemented |
| GOV-AC-10 | AI conflicts and correlated-error limitations addressed | Defined; exercise pending |
| GOV-AC-11 | Risk and incident response controls documented | Proposed; operating procedure pending |
| GOV-AC-12 | Subscriptions separated from API billing/integration | Documented; accounts not verified |
| GOV-AC-13 | Link to M0 blockers and acceptance IDs explicit | Defined; human reconciliation pending |
| GOV-AC-14 | Human decision form has actual signature and artifact hash | **NOT MET** |
| GOV-AC-15 | M0 remains NO-GO pending blockers and final gate | **Maintained** |

## 15. Decision and adoption record (uncompleted)

**Proposed owner decision**: `[ ] APPROVE v1.0 AS GOVERNANCE BASELINE   [ ] REQUEST CHANGES   [ ] REJECT`  
**Owner:** Chieng Sisovin  
**Decision source / authenticated reference:** `PENDING`  
**Exact document SHA-256:** `TO_BE_COMPUTED_AFTER_FREEZE`  
**Decision date and time:** `PENDING`  
**Conditions / limitations:** `PENDING`  
**External specialist review needed for:** `PENDING, subject to SE-01 / SE-04 and risk decisions`  
**GitHub Issue / PR or controlled document link:** `PENDING`  
**Independent human reviewer count:** `0` (as at preparation; sole owner review not yet documented on this version)

A reviewer may approve the **collaboration framework as a working method** while leaving security/architecture sign-off and the M0 exit gate blocked. Adoption does not automatically close PM-02 or authorize any real-data provider egress.

## Appendix A — Reusable review record

```text
Review ID:
Milestone / Requirement ID / Finding ID:
Review perspective:
AI system and actual model/version (if known):
Input artifacts + SHA-256:
Evidence references:
Findings (supported / contradicted / unverified):
Security and privacy impact:
Human reviewer: Chieng Sisovin
Reviewer independence: SINGLE-OWNER / NOT INDEPENDENT
Decision: APPROVE / CHANGES REQUIRED / REJECT / DEFER
Decision scope, conditions, due date and risks:
Authentic approval reference / timestamp:
```

## Appendix B — Reusable cross-AI response format

```text
WORK_ID / REVIEW_ID:
Assigned AI / role:
Version of project context used:
Task completed? PROPOSED / EXECUTED / BLOCKED / PARTIAL:
Sources used (URL/path + version):
Facts verified:
Assumptions and gaps:
Technical recommendation and alternatives:
Threats and permission implications:
Actual commands/tests executed, if any:
Output artifact paths and SHA-256, if computed:
Unresolved disagreements:
Requested human decision:
```

## Appendix C — Working source references and authority

### Internal source-of-truth documents (merged GitHub `main`)

- [M0 acceptance criteria](https://github.com/sisovin/ai-bos/blob/main/docs/governance/m0/rc2/docs/06-ACCEPTANCE-CRITERIA.md) (`M0-AC-014–020`).
- [Requirements traceability and open decisions](https://github.com/sisovin/ai-bos/blob/main/docs/governance/m0/rc2/docs/07-TRACEABILITY-REVIEW-APPROVAL.md) (`OD-001–012`).
- [Human sign-off form](https://github.com/sisovin/ai-bos/blob/main/docs/governance/m0/rc2/docs/10-HUMAN-SIGNOFF-FORM.md) (blank template, no signatures).
- [M0 review action gate](https://github.com/sisovin/ai-bos/blob/main/docs/governance/m0/rc2/docs/17-REVIEW-ACTION-GATE.md) (six blockers and five functions).
- [M0 acceptance sequencing erratum](https://github.com/sisovin/ai-bos/blob/main/docs/governance/m0/evidence-management/governance/M0-ACCEPTANCE-SEQUENCING-ERRATUM.md) (proposed clarification).
- [M0 system architecture](https://github.com/sisovin/ai-bos/blob/main/docs/governance/m0/rc2/docs/03-SYSTEM-ARCHITECTURE.md) (multi-tenant, multi-LLM, workflow approval constraints).
- [M0.2 workstream Issue #2](https://github.com/sisovin/ai-bos/issues/2).

### External vendor references (informational, not project approvals)

- [GitHub: Copilot cloud agent risks and mitigations](https://docs.github.com/en/copilot/concepts/security-governance-and-network-settings/risks-and-mitigations).
- [GitHub: Using Copilot code review](https://docs.github.com/en/copilot/how-tos/copilot-on-github/use-copilot-agents/copilot-code-review).
- [Google: Gemini API pricing and billing](https://ai.google.dev/gemini-api/docs/pricing).
- [OpenAI: ChatGPT and API billing are separate](https://help.openai.com/en/articles/9039756-managing-billing-for-chatgpt-and-the-api-platform).
- [Anthropic: Claude Platform documentation](https://docs.anthropic.com/en/docs/overview).

