# GOV-ERR-002 — Multi-AI Work-Packet Compatibility and Approval-Status Clarification v1.0.1

**Status:** CONTROLLED TECHNICAL CORRECTION FOR PR #3 REVIEW. NOT AN M0 GATE APPROVAL.  
**Prepared:** 2026-12-10 (Asia/Phnom_Penh)  
**Owner:** Chieng Sisovin, sole human Project Owner  
**Source policy:** [Framework v1.0](AI-BOS_Multi-AI_Collaboration_Governance_Framework_v1.0.md)  
**Source amendment:** [GOV-CHG-001 v1.0](GOV-CHG-001_Single-Owner_AI-Assisted_Review_Amendment_v1.0.md)  
**Canonical operational work-packet template:** [v1.0.1](Multi-AI_Work_Packet_Template_v1.0.1.json)

## 1. Review issue and disposition

PR #3 reviewers identified a mismatch between the framework's *20 mandatory named work-packet fields* in Section 7 and the example/template originally supplied with v1.0. The v1.0 example was fictional and the v1.0 template was intentionally unfilled, but neither is an acceptable implementation of the mandatory field contract. This was a **real documentation defect**, not evidence of policy approval or a reviewer signature.

**Correction:** The unchanged v1.0 policy's Section 7 field list remains normative. The new **v1.0.1 template** implements **all 20 fields using the exact property names**, at the top level. The earlier `Multi-AI_Work_Packet_Template_v1.0.json` and the Section 7.1 inline example are **historical illustrations only and MUST NOT be used as operational authorizations or declared schema-conformant**. No real task may use them to bypass controls.

## 2. Mandatory field correspondence

| Mandatory policy field | v1.0.1 JSON property / enforcement meaning |
|---|---|
| `work_id` | Unique work identifier; placeholder not executable |
| `parent_issue` | Source GitHub issue or equivalent reviewed parent |
| `milestone` | Current authorized milestone, not automatic permission |
| `requester` | Human owner identity, role, and authentication reference |
| `approved_scope` | Explicit human-authorized task scope; null in unused template |
| `risk_class` | L0/L1/L2/L3 determined before actual use; null blocks |
| `data_classification` | PUBLIC/INTERNAL/CONFIDENTIAL/RESTRICTED; null blocks |
| `allowed_sources` | Positive allowlist of exact approved inputs |
| `source_versions/hashes` | Each allowed input version/commit and verified SHA-256 |
| `assigned_AI_role` | Named system and bounded role, never implicit |
| `tools_allowed` | Positive allowlist, empty by default |
| `prohibited_actions` | Explicit denials retained for any handoff |
| `expected_deliverables` | Output artifact contract |
| `acceptance_tests` | Tests and evidence required; not inferred from AI output |
| `handoff_destinations` | Exact approved recipient paths/systems, empty by default |
| `due_context` | Due time, expiry and timezone, all unfilled except timezone |
| `budget_cap` | Spend/provider-call/token limits; zero and disabled by default |
| `reviewer` | Human owner and review-function identity; independence disclosure |
| `approval_state` | DRAFT_NOT_APPROVED; must be advanced via owner evidence |
| `trace_id` | Non-null traceable correlation ID before actual handoff |

The schema also has `approval_binding`, `evidence`, `execution` and `independence` protections. An unfilled field, a placeholder SHA, an empty allowlist, an absent reviewer decision, an expired approval or a zero spend cap cannot authorize work. Never infer permission from the mere presence of JSON keys.

## 3. Status chronology and interpretation

1. **2026-12-10, document preparation:** Framework v1.0 was created with status **DRAFT FOR SOLE OWNER REVIEW**. GOV-CHG-001 was created as **PROPOSED / NOT APPROVED**, with blank decision fields. Those are **historical source statuses at preparation time**, accurately preserved byte for byte.
2. **Subsequent owner chat approval:** Chieng Sisovin approved the v1.0 Word framework and GOV-CHG-001 as a **working policy / proposed single-owner review method**. [GOV-DEC-001](GOV-DEC-001_Owner_Adoption_Record.md) records that separate later event. Approval of that working method **does not** itself approve a baseline or satisfy individual M0 acceptance tests.
3. **Authenticated GitHub owner comment on PR #3 (2026-12-10 at 13:28:45 UTC):** The owner approved the exact source PR's *working collaboration model*, explicitly **not its merge** and explicitly requiring template reconciliation before operational use. GitHub does not allow the PR author to formally approve their own PR.
4. **This v1.0.1 technical correction:** Does not rewrite the approved source and does not claim a new signed human decision. It gives a coherent canonical work-packet representation for later owner-controlled use. Any live work packet requires separately authenticated action-specific approval.

**Current status:** v1.0 is owner-adopted as working collaboration policy; the recorded v1.0 source remains historically marked draft. GOV-CHG-001 is endorsed as a review method with limitations, but formal acceptance of revised M0 tests, independent specialist assurance where needed and final baseline sign-off **remain outstanding**. **M0 NO-GO. M1 NOT AUTHORIZED.**

## 4. Change control and verification gates

- Do not modify source Framework v1.0 or GOV-CHG-001 v1.0 to rewrite their preparation history.
- Do not use v1.0 packet as a canonical schema; new work packets use v1.0.1 with all 20 named fields.
- Before executing a packet, validate field presence, real source hashes, scope, destinations, expiry and risk, and obtain an authenticated owner approval bound to the exact payload and target. The v1.0.1 file is a **template** only, not an approval or executed workflow.
- Review all GitHub changes and ensure `docs/governance/m0/manifest.json` remains complete and consistent with tracked bytes.
- If a qualified independent human reviewer is required for an unresolved security/privacy matter, **stop**. Four AI systems are not four independent human approvals.
- This correction does **not** close `PM-02`, clear `M0-AC-014`–`018`, resolve any of the six blockers, approve provider egress or authorize M1.

## 5. Review-thread traceability

- [Field list / template mismatch](https://github.com/sisovin/ai-bos/pull/3#discussion_r4872963630) — corrected via canonical v1.0.1 template.
- [Historical status vs later approval](https://github.com/sisovin/ai-bos/pull/3#discussion_r4872963730) — explained by source chronology above and GOV-DEC-001.
- [README approved vs historical draft](https://github.com/sisovin/ai-bos/pull/3#discussion_r4872963804) — index status made explicit.
