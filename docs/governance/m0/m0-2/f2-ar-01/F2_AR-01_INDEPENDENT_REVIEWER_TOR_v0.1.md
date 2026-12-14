# F2 / AR-01 — Terms of Reference for an Independent Architecture & Tenant-Isolation Reviewer v0.1

**Project:** AI-BOS (AI Business Operating System) | **Milestone:** M0 — Requirements & Architecture
**Issued by:** Chieng Sisovin, Project Owner | **Drafted by:** AI assistant (Claude), 2026-12-14
**Status:** DRAFT — not yet issued; the owner must review it and fill the fields marked **OWNER**.

## 1. Purpose

AI-BOS is a Khmer-first, multi-tenant platform. It hosts AI agents that act for businesses. Its pilot workflow is healthcare/NGO monthly reporting on synthetic or de-identified data.

The project has one human owner. Its governance requires a **qualified reviewer who is independent of the owner** to assess the architecture and tenant-isolation design (review function **F2**) before the design can be approved. The owner cannot certify this themselves, and AI analysis does not count.

The reviewer's decision is required evidence for:
- `EV-AR-01-04`: the architect and security review decision for blocker AR-01;
- `EV-PM-02-03`, function F2;
- `M0-AC-015`: architecture and ADRs approved.

## 2. Scope

**In scope:**
- Canonical organization hierarchy: platform, tenant, business, branch, department.
- Principal and membership model, and cross-business grants.
- Role and permission model.
- Logical data model, ownership and composite-key constraints.
- PostgreSQL RLS as defense in depth, including connection-pool safety and bypass roles.
- Isolation across API, workers, Redis cache, object storage, vector/RAG retrieval and logs.
- Agent identity and delegation ceilings.
- ADR-001–006 as they bear on these points.
- The design-time isolation test specification for M1.

**Out of scope:**
- Source code. None exists at M0.
- Penetration testing and runtime tests.
- Provider/legal privacy terms (SE-04).
- KPI definitions (DO-01).
- Khmer UI (KH-01).
- Production hosting (an M10 decision).

## 3. Materials

**Stage 1 (current design):**

| Artifact | SHA-256 (Git blob) | Bytes |
|---|---|---|
| `rc2/docs/03-SYSTEM-ARCHITECTURE.md` | `f60f97cd25ca2705625ecf916f95f9779e71c89b029fde025e30955d73cd79a8` | 6,599 |
| `rc2/docs/04-ADR.md` | `4fafa19fff3f8a4acba17027e2a45266a3db40379d7a4abd28fcdc8a55fdce69` | 8,069 |
| `rc2/docs/13-DESIGN-RECONCILIATION.md` (§B–§D) | `ff4a383a286db3b091406b0193efffe15377254b21bd0bc56bcdf71ad93774c1` | 7,949 |
| `rc2/docs/02-SRS.md` (§3.1, §5, §7, §9) | `e08f6c37e2ffd0039ca9b81171a2228dd77da84e6f2f65794b63f9617e65e68f` | 8,120 |
| `rc2/docs/05-THREAT-MODEL.md` (TM-001/002/003/005/017) | `df50e069c6b8cff772aecaf028e65c3cddee1d0b1eba978678670f8601633557` | 7,772 |
| `evidence-management/templates/AR-01-CLOSURE-TEMPLATE.md` | `0f8de6e0d1a2cecc6cecea4c6f608ce5b1aa7eae9fccfd6feb985a94ad887a61` | 2,592 |

**Stage 2 (to be supplied):**
- The AR-01 package, EV-AR-01-01..03: hierarchy ADR, ERD and ownership matrix, permission matrix.
- The isolation test matrix.
- Revised 03/04.

All of these will have exact hashes.

**AI pre-review:** [F2_AR-01_AI_PRE-REVIEW_v0.1.md](F2_AR-01_AI_PRE-REVIEW_v0.1.md). To limit anchoring bias, **form your own view of the stage-1 materials before reading it**. You may then agree with, reject or add to its findings. It is not evidence and carries no weight in your decision.

**Hash check before review (required):** `git show <commit>:<path> | sha256sum`, or `Get-FileHash` on a file downloaded from GitHub's *raw* view. Record any mismatch and stop.

## 4. Two-stage engagement

| Stage | When | Output |
|---|---|---|
| **1 — Design consultation** | Now, before the AR-01 decisions are fixed | Findings list (Blocking / Major / Minor) and answers to the questions in §5. **No approval decision.** |
| **2 — Decision review** | After the owner freezes the AR-01 package | Decision on the exact artifact hashes: APPROVE / REQUIRE CHANGES / REJECT, with conditions |

Stage 1 finds problems while they are cheap to fix. Stage 2 alone is valid as evidence, but it is likely to end in REQUIRE CHANGES.

## 5. Review questions

1. Is the canonical hierarchy unambiguous? Is every entity's ownership level defined?
2. Is deny-by-default cross-business access actually enforceable? Consider tenant-level memberships, tenant-owner self-grants and administrator roles.
3. Do the composite keys prevent every possible tenant/business mismatch?
4. Is the RLS design fail-closed, transaction-local, safe under connection pooling, and free of runtime bypass roles?
5. Is isolation specified for workers, cache (including authorization caches), object storage, vector retrieval and logs, and is it testable?
6. Is the agent identity and delegation ceiling defined for runs with no human present, and after revocation?
7. Does the isolation test matrix cover each actor × relationship × surface combination needed for the M1 gate?
8. Is the shared-schema choice (ADR-002) acceptable for the healthcare/NGO pilot data classes? Under what triggers should a higher-isolation tier apply?
9. Are any residual risks severe enough that the design must not proceed to M1?

## 6. Reviewer qualifications and independence

**Required (OWNER to confirm):**
- Demonstrable experience designing or reviewing **multi-tenant SaaS** authorization and data isolation.
- Hands-on **PostgreSQL** experience, including **row-level security**.
- Familiarity with application-security threat modelling (for example STRIDE and the OWASP authorization classes).

**Desirable:**
- Experience with health or other sensitive-data systems.
- Experience with LLM/RAG access control.
- Ability to read Khmer is *not* required; all F2 materials are in English, with some Khmer context.

**Independence (all must hold; the reviewer declares them in writing):**
- [ ] Did not author or co-author the reviewed artifacts.
- [ ] No employment, family, or financial relationship with the owner that could influence the decision, other than the fee for this review.
- [ ] No financial interest in AI-BOS.
- [ ] Will state any conflict that arises during the review.

## 7. Deliverables

1. **Conflict and independence declaration:** name, qualifications summary, and the §6 checklist.
2. **Findings report:** ID, severity, artifact and section, issue, recommendation.
3. **Decision record** (stage 2 only): the [F2 decision form](../pm-02/ev-pm-02-03/EV-PM-02-03_F2_ARCHITECTURE_DECISION_RECORD_v0.1.md) fields. It covers exact hashes reviewed, decision, rationale, conditions, residual risks and expiry.
4. **Authentication:** one of the following.
   - A comment from the reviewer's **own** GitHub account on the designated PR; or
   - a signed PDF with the reviewer's identity verifiable by the owner.

   The owner and the AI must not post or sign on the reviewer's behalf.

## 8. Rules

- **Data:** no real patient, personal or confidential business data is shared or needed. If any appears, stop and report it.
- **Confidentiality:** **OWNER**. Decide whether an NDA is required.
- **AI use by the reviewer:** permitted for assistance. The reviewer must disclose it, and the judgement and decision must be the reviewer's own.
- **No implied approval:** a stage-1 report, a meeting or a chat message is not an approval. Only the stage-2 authenticated decision counts.

## 9. Engagement terms (OWNER to fill; the AI does not set them)

| Item | Value |
|---|---|
| Reviewer name and organization | **OWNER** |
| Fee and payment terms | **OWNER** |
| Estimated effort | **OWNER**, with the reviewer's own estimate |
| Stage 1 / stage 2 target dates | **OWNER** |
| Communication channel and PR for decisions | **OWNER** |
| NDA required? | **OWNER** |

Engaging a reviewer and spending money are owner decisions. This draft does not commit to either.

**Status:** DRAFT TOR / NOT ISSUED / AR-01 OPEN / PM-02 OPEN / M0 NO-GO.
