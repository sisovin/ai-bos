# PM-02 — Approval Authority, Permissions & Separation-of-Duties Matrix v0.1

**Status:** PROPOSED FOR HUMAN REVIEW | **Finding:** PM-02 OPEN  
**Baseline:** [Multi-AI Governance Framework v1.0](../../proposals/AI-BOS_Multi-AI_Collaboration_Governance_Framework_v1.0.md) and [canonical work packet v1.0.1](../../proposals/Multi-AI_Work_Packet_Template_v1.0.1.json)

## 1. Decision/RACI matrix

Codes: **A** accountable human; **R** executes only after authorization; **C** consultative analysis; **V** independently verified by real tools/procedure; **BLOCK** not permitted.

| Action / decision | Owner (one human) | ChatGPT | Gemini | Claude | Copilot | Required evidence and gate |
|---|---|---|---|---|---|---|
| Requirements & scope draft | A | R/C | C | C | C | Versioned PRD/SRS, owner review |
| Architecture alternatives | A | R/C | C | C | C | ADR, explicit tenant/security risks |
| Security/privacy analysis | A for decision, not independent assurance | C | C | C | C | Threat register, independent assessment where required |
| Domain KPI methods | A | R/C | C | C | C | Golden fixtures, approved dictionary |
| Khmer language/UX | A | R/C | C | C | C | Glossary, rendering/UAT evidence |
| Read public/reference project sources | A for scope | R if allowed | R if allowed | R if allowed | R if allowed | Named work packet with source allowlist |
| Read confidential or restricted files | A only within approved policy | BLOCK by default | BLOCK | BLOCK | BLOCK | Approved classification, region/retention, least-privilege grant |
| Create documentation branch/PR | A authorizes | R if tools granted | C | C | R if granted | Exact base SHA, diff review, audit trace |
| Commit to protected/default branch | A, separate approval | BLOCK by default | BLOCK | BLOCK | BLOCK | Human-controlled branch rules |
| Merge PR / deploy / publish | A after separate exact-action decision | BLOCK by default | BLOCK | BLOCK | BLOCK | Decision bound to reviewed commit/diff and destination |
| Use paid API / transfer sensitive data | A subject to provider policy | BLOCK by default | BLOCK by default | BLOCK by default | BLOCK by default | Budget + terms + privacy/egress approval |
| Validate evidence hash/test | A reviews outcome | R may calculate | C | C | C | Actual executable check and independent reproducibility |
| Declare independent specialist sign-off | Cannot self-certify | BLOCK | BLOCK | BLOCK | BLOCK | Separately appointed qualified human |
| Mark blocker closed / M0 GO / M1 authorized | A only **after all applicable gates** | BLOCK | BLOCK | BLOCK | BLOCK | Signed final decision, 6 blockers, 19 ACs, evidence |

AI role selection describes intended responsibilities, **not provider/tool connectivity**. Each service must be explicitly connected and approved before actual use. GitHub Copilot review is not a human signature.

## 2. Autonomy rules and default deny

| Level | Description | Authority | Default |
|---|---|---|---|
| L0 | Explanation/research using already authorized non-sensitive context | User task prompt | Allowed within scope; cite sources |
| L1 | Draft analysis/docs and non-sensitive sandbox work | Owner-approved task boundaries | Allowed only for specific scope |
| L2 | GitHub issue/branch/PR changes, file writes, model calls or costed actions | Explicit scoped owner permission, approved work packet | DENY if scope/approval/evidence absent |
| L3 | Merge, destructive operations, live production, data egress, regulated/health data, secrets | New explicit exact-action authorization, required controls and any independent review | DENY BY DEFAULT; cannot bypass critical gate |

No subscription plan alone confers repository access, API permission, privacy authorization or reusable approval. Ownership of the project is not a blanket permission to use a paid endpoint.

## 3. Approval lifecycle

Use the existing governance lifecycle `PROPOSED -> REVIEWED -> READY_FOR_OWNER -> APPROVED/REJECTED/REVISION_REQUESTED -> EXECUTED/EXPIRED/CANCELLED/UNCERTAIN`. For each approved operation bind **who, source decision reference, exact action and payload hash, destination, target branch/commit, risk/data class, budget, issued/expiry time and revocation policy**.

A changed payload/destination is a **new approval request**. An indeterminate post-execution outcome becomes `UNCERTAIN`; no automatic retry of irreversible side effects with old approval. Tool access checks must be repeated at execution time.

## 4. Separation of duties and conflict record

- One human cannot produce independent peer separation from themselves. This is an **acknowledged structural independence limitation**, not `No conflict`.
- AI challenge is not an independent licensed security/privacy review.
- A reviewer who drafted the artifact may still record a sole-owner decision, with `independence: SINGLE_OWNER_AI_ASSISTED_NOT_INDEPENDENT`, unless an independent specialist is required; in that case keep the control BLOCKED.
- An AI cannot attest human credentials, sign a consent form, approve a risk on behalf of a human, close PM-02 or issue M0 GO.
- No delegation is active to another person or AI for final gate authority.

## 5. Human attestation fields (unfilled)

- Owner legal/project authority reference: **PENDING**.
- Actual conflict-of-interest declaration and accepted compensating controls: **PENDING**.
- Reviewer decision reference linked to this exact document version/hash: **PENDING**.
- Any required independent qualified reviewer identity: **NOT APPOINTED**.
- Effective date after owner decision: **PENDING**.

**Disposition:** PREPARED / NOT VERIFIED / PM-02 REMAINS OPEN / M0 NO-GO.
