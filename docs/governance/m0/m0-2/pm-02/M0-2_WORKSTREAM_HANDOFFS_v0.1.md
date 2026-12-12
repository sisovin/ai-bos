# M0.2 — Sequenced Architecture, Security, Privacy, M&E and Khmer Workstreams v0.1

**Baseline:** merged PR #3 Multi-AI Governance v1.0 and canonical work-packet template v1.0.1  
**Project Owner:** Chieng Sisovin | **Status:** PLANNED REVIEWS, NOT IMPLEMENTED  
**Scope:** Source-backed design and evidence preparation only. **M0 remains NO-GO / M1 unauthorized.**

## 1. Owner-approved execution order (2026-12-12)

**Authorization source:** AI-relayed owner decision (Chieng Sisovin) captured on 2026-12-12 for execution sequencing. This is **not** a substitute for authenticated GitHub human signature artifacts required by PM-02 closure evidence.

| Order | Execution step | Required evidence before completion | Tracking | Current status |
|---|---|---|---|---|
| 1 | PM-02 — single-owner authority and evidence controls | Authenticated owner authority/conflict attestation and `EV-PM-02-01..03` evidence, including five function-specific human decisions bound to reviewed hashes | [PR #4](https://github.com/sisovin/ai-bos/pull/4) | **IN PROGRESS / NOT CLOSED** |
| 2 | AR-01 — canonical multi-tenant architecture | Owner-reviewed hierarchy, permissions/isolation decisions and `EV-AR-01-01..04` | [Issue #5](https://github.com/sisovin/ai-bos/issues/5) | OPEN |
| 3 | SE-01 — security threat/risk register | 18/18 treatment records with named risk owners, mitigations, residual ratings, verification and human decisions | [Issue #6](https://github.com/sisovin/ai-bos/issues/6) | OPEN |
| 4 | SE-04 — provider data egress/privacy | Classification and provider/legal/region/retention evidence, authorized recipients and deny-by-default for restricted data | [Issue #7](https://github.com/sisovin/ai-bos/issues/7) | OPEN |
| 5 | DO-01 — healthcare/NGO reporting | Reviewed KPI dictionary with lineage, unit semantics, missingness policy and independently checked synthetic golden data | [Issue #8](https://github.com/sisovin/ai-bos/issues/8) | OPEN |
| 6 | KH-01 — Khmer-first localization | Owner-reviewed glossary, locale conventions and rendering/UAT evidence | [Issue #9](https://github.com/sisovin/ai-bos/issues/9) | OPEN |
| 7 | Resolve remaining findings | 11 HIGH + 8 MEDIUM disposition records with closure evidence or permitted, human-approved, dated deferrals linked to original IDs | [Issue #2](https://github.com/sisovin/ai-bos/issues/2) | 19 OPEN |
| 8 | M0 final acceptance gate | `M0-AC-001..019` evidence + final human `M0-AC-020` GO/CONDITIONAL GO/NO-GO artifact and verified hash | [`M0-FINAL-GATE-DECISION.md`](../../evidence-management/governance/M0-FINAL-GATE-DECISION.md) | NO-GO |

**Immediate next action:** owner submits an authenticated GitHub PM-02 authority/conflict attestation referencing PR #4 reviewed head `be92d59f8a45e002a18056d979de848513ba88a5`.  
**Boundary:** PR #4 is OPEN/UNMERGED; PM-02 remains OPEN; M0 remains NO-GO; M1 is not authorized.

## 1.1 Sequencing and permitted parallel draft preparation

```text
PM-02 owner authority and conflict/independence review (first, remains OPEN)
      |
      +--> AR-01 tenant/ownership/permission model ---> SE-01 risk register review
      |             |                                  |
      |             +----------------------------------+--> SE-04 provider/privacy egress
      |
      +--> DO-01 M&E dictionary/KPI source specification (can draft in parallel)
      |
      +--> KH-01 Khmer glossary/UX checks (can draft in parallel)
      |
      +--> five function-specific human decisions --> QA evidence gates --> owner final decision
```

Preparation may proceed in parallel for draft preparation only. **Formal approval of dependent decisions must await prerequisite design and evidence.** No provider calls, data imports, migrations or production deployment.

## 2. Architecture: AR-01 (BLOCKER)

**Source:** RC2 `09-ISSUE-REGISTER.csv` AR-01; `07-TRACEABILITY-REVIEW-APPROVAL.md` OD-001, OD-003 and `M0-AC-006`.

**Question to decide:** What are the canonical tenancy and business ownership boundaries? How do `tenant`, `business`, `branch`, `department`, `principal`, `membership` and cross-business grants interact?

**Required review draft:**
- Versioned canonical hierarchy proposal showing whether Branch and Department are scoped within Business and Tenant; all IDs and ownership constraints.
- Logical ERD showing primary keys, composite FKs and cross-tenant invariants.
- Permission matrix for owner/admin/agent/viewer and cross-business grants, with revocation semantics.
- Tenant isolation test specification for DB RLS, worker context, cache, object storage, vector/RAG and logs. Negative access tests specified; **not claimed executed**.
- Explicit list of alternative models, rejection reasons, ADR link and open concerns.

**Evidence:** `EV-AR-01-01..04` exact artifacts, reviewer decision and hashes; see [existing AR-01 closure template](../../evidence-management/templates/AR-01-CLOSURE-TEMPLATE.md).

**AI handoff:** ChatGPT draft architecture alternatives; Claude challenged isolation assumptions; Gemini research comparison **only when actually invoked and authorized**. Copilot may implement only in later authorized milestone. **Owner decides; qualified review required for unresolved critical isolation risk**.

**Exit:** Owner-approved canonical hierarchy/ERD/permission design and separately reviewed security evidence. **AR-01 remains OPEN.**

## 3. Security: SE-01 (BLOCKER)

**Source:** RC2 issue `SE-01`, `05-THREAT-MODEL.md`, `M0-AC-009` and `M0-AC-016`.

**Required draft for all 18 TM entries:** named real human risk owner; likelihood, impact, inherent rating, explicit mitigations, residual rating, treatment status, reviewer, due date, evidence paths; threat/control ID traceability. Distinguish **risk treatment drafted**, **independently validated**, **human accepted** and **still critical/blocking**.

**Priority abuse cases:** tenant isolation failures; prompt injection or tool overreach; cross-provider leakage; approval replay or tampered payloads; poisoned retrieval context; compromised secrets; missing or ambiguous audit events; worker retry and `UNCERTAIN` outcomes.

**Technical checks to design:** denied cross-tenant access, permission-revocation recheck, approval payload/destination binding, idempotency, egress deny by default, logging of actor and business scope.

**Evidence:** `EV-SE-01-01..03` and complete 18-row treatment record, with signed human decisions and qualified review of any unresolved critical exposure. Risk register workbook status is **not** the underlying evidence.

**Exit:** human decision recorded for each threat; no critical risk silently accepted. **SE-01 remains OPEN.**

## 4. Privacy and LLM providers: SE-04 (BLOCKER)

**Source:** `SE-04`, `OD-007`, `OD-008`, `M0-AC-012/016` and existing `SE-04` closure template.

**Required draft:**
- Data-classification matrix: PUBLIC, INTERNAL, CONFIDENTIAL, RESTRICTED. Default **DENY external egress** for confidential/restricted material absent authorized policy.
- Approved purposes and data minimization/redaction; no real patient identifiable information in sample tests.
- Per-provider entries for OpenAI, Gemini, Claude: *actual* intended product/API, processor and retention terms, allowed region, logging and opt-outs, cost ceiling and signed acceptance. Do not infer from subscriptions.
- Exact destination/endpoint binding and approval revocation, key custody, and auditable "what left, when, under what authority" record.
- Explicit prohibited operations and incident/uncertain-send handling.

**Evidence:** `EV-SE-04-01..04` plus owner-approved provider-region/retention matrix; signatures and checked effective terms. **Provider API eligibility and specific legal terms have NOT been verified**.

**Exit:** no sensitive egress enabled unless policy is genuinely approved and independently validated where required. **SE-04 remains OPEN.**

## 5. Healthcare & NGO indicator reporting: DO-01 (BLOCKER)

**Source:** `DO-01`, `OD-002`, `M0-AC-017`, `14-PILOT-DATA-DICTIONARY-TEMPLATE.md`.

**Required draft:** versioned pilot data dictionary with `indicator_id`, plain-language definition, numerator, denominator, eligibility, age/period unit, geography/OD/HC/village grain, source name & column, disaggregation, aggregation, duplicates, zero/missing/not-reported/not-applicable taxonomy, estimate rules and owner.

**Safe fixtures:** synthetic, de-identified sample administrative/M&E records only. Include edge cases with 60-month out-of-range record, age stored as text, duplicates, partial reporting periods and numerator/denominator mismatches. Produce independently hand-calculated expected values; if unexecuted mark tests **NOT RUN**.

**Evidence:** `EV-DO-01-01..04`, golden dataset checks, lineage, controlled change history, sole owner domain decision. **No actual field/patient records included**.

**Exit:** reviewed KPI dictionary, expected calculations and actual test outputs. **DO-01 remains OPEN.**

## 6. Khmer-first localization: KH-01 (BLOCKER)

**Source:** `KH-01`, `OD-011`, `M0-AC-011/018`, `15-KHMER-LOCALIZATION-REVIEW.md`.

**Required draft:** Khmer/English glossary with stable IDs for agent, task, pending approval, approved, rejected, evidence, unverified, risk, tenant, business, privacy and errors. Owner selects final translations based on context rather than assuming AI fluency is linguistic certification.

**UAT checklist:** Unicode composition/normalization, line breaking, number/date display rules, `Asia/Phnom_Penh` timezone, mobile/desktop typography, keyboard focus and screen-reader accessibility, export font fallback and source-data preservation. Record screenshots or verified rendering outputs only after real UAT.

**Evidence:** `EV-KH-01-01..03`, reviewer-approved glossary and actual UI test results tied to commit/hash. **No visual UAT has been run**.

**Exit:** five-perspective process does not substitute for these language/test records. **KH-01 remains OPEN.**

## 7. Remaining findings and the final gate

The original 25-issue RC2 register remains authoritative: **6 BLOCKER (including PM-02), 11 HIGH, 8 MEDIUM**. After individual workstream review, record allowed dispositions for the other 19 issues, complete `M0-AC-001..019` and separately capture owner `M0-AC-020` final decision as specified by the controlled acceptance sequencing erratum.

The current work is **preparation**, not completion. Human reviewer decisions, actual evidence and a final gate are still outstanding.

## 8. Suggested immediate checkpoints (no fabricated deadlines)

| Order | Gate | Accountable human | What would substantiate completion |
|---|---|---|---|
| 1 | PM-02 review record | Owner | Roster, conflict attestation, function decisions, exact artifacts and hashes |
| 2 | AR-01 candidate design | Owner | Hierarchy/ERD, access-control boundary and security reviewer challenge |
| 3 | SE-01 + SE-04 risk/privacy review | Owner | 18 treatments, provider/retention/region matrix and independent assurance where required |
| 4 | DO-01 domain validation | Owner | Approved data dictionary and reproducible synthetic golden tests |
| 5 | KH-01 localization validation | Owner | Khmer glossary, locale decisions and actual render/UAT evidence |
| 6 | M0 controlled decision | Owner | Complete original acceptance gate, all disposition evidence and signed decision |

For any AI handoff, use [work packet v1.0.1](../../proposals/Multi-AI_Work_Packet_Template_v1.0.1.json); do not invent model invocations or provider access.
