# F2 / AR-01 — AI Technical Pre-Review of Architecture & Tenant Isolation v0.1

> **AI PRE-REVIEW — NOT INDEPENDENT ASSURANCE — NOT A HUMAN DECISION.**
> This report is consultative analysis (role **C** in the [Permission/SoD Matrix](../pm-02/PM-02_PERMISSION_AND_SOD_MATRIX_v0.2.md) §1). It cannot approve, sign off, or satisfy the independent-review requirement for F2. Under Option A, F2 needs a qualified independent human reviewer (see the [ToR](F2_AR-01_INDEPENDENT_REVIEWER_TOR_v0.1.md)).

| Field | Value |
|---|---|
| Function / finding | F2 Architecture / ADR / tenant isolation — blocker **AR-01**; related AR-02, AR-04, SE-02 |
| Acceptance criteria touched | M0-AC-005, M0-AC-006, M0-AC-007, M0-AC-015 |
| Requested by | Chieng Sisovin, Project Owner, 2026-12-14 (chat instruction) |
| AI system actually used | Claude Opus 5.5 (`claude-opus-5-5`) in Claude Code. No other model was invoked, and there was no second-model challenge. |
| Method | Document desk review only. No code, database or test was run, because none exists at M0. |
| Prepared | 2026-12-14 (ICT) |
| Repository state reviewed | commit `f77d35ab3d8cc7aef3d8a9c35555cfa986f92053` |

## 1. Exact artifacts reviewed (Git blob bytes)

| Artifact | SHA-256 | Bytes | Role in review |
|---|---|---|---|
| `rc2/docs/03-SYSTEM-ARCHITECTURE.md` | `f60f97cd25ca2705625ecf916f95f9779e71c89b029fde025e30955d73cd79a8` | 6,599 | **F2 primary** |
| `rc2/docs/04-ADR.md` | `4fafa19fff3f8a4acba17027e2a45266a3db40379d7a4abd28fcdc8a55fdce69` | 8,069 | **F2 primary** |
| `rc2/docs/13-DESIGN-RECONCILIATION.md` | `ff4a383a286db3b091406b0193efffe15377254b21bd0bc56bcdf71ad93774c1` | 7,949 | Candidate AR-01/AR-02 resolutions (§B, §C) |
| `rc2/docs/02-SRS.md` | `e08f6c37e2ffd0039ca9b81171a2228dd77da84e6f2f65794b63f9617e65e68f` | 8,120 | Requirements §3.1, §5, §7, §9 |
| `rc2/docs/01-PRD.md` | `ca19626d9e64375f0fe20216b10c614364e08e85abcda3afce4cc2f22640bae2` | 13,944 | Personas, FR-003/004/022/023, open decisions §10 |
| `rc2/docs/05-THREAT-MODEL.md` | `df50e069c6b8cff772aecaf028e65c3cddee1d0b1eba978678670f8601633557` | 7,772 | TM-001/002/003/005/017 |
| `rc2/docs/07-TRACEABILITY-REVIEW-APPROVAL.md` | `461bfeec351512603f98a90af2ed3aaa7c08542d0078f617474ba51b7dd04199` | 4,525 | OD-001, OD-003 |
| `rc2/docs/09-ISSUE-REGISTER.csv` | `10dc814b3a1297fbec6a006c7e0952ee8640998404a6fa18fb66f0a109d83d52` | 11,452 | AR-01..05, SE-02 |
| `evidence-management/templates/AR-01-CLOSURE-TEMPLATE.md` | `0f8de6e0d1a2cecc6cecea4c6f608ce5b1aa7eae9fccfd6feb985a94ad887a61` | 2,592 | Required AR-01 decisions and evidence |

Paths are relative to `docs/governance/m0/`.

## 2. Summary

**AI technical disposition for F2: REQUIRE CHANGES.** This is not a decision.

The direction is sound. It uses a shared schema with `tenant_id`/`business_id`, server-derived context, application authorization as the primary control, RLS as defense in depth, deny-by-default cross-business access, and re-authorization in workers. However, the documents **explicitly leave the AR-01 decisions open** (PRD §10 items 1 and 3; SRS §9; 13 §B "candidate decision"; ADR-002 "Proposed"). The three hierarchy descriptions also contradict each other. An APPROVE today would approve a design that has not been decided.

| Severity | Count | Meaning |
|---|---|---|
| **Blocking** | 7 | Must be decided or fixed before F2 can honestly APPROVE |
| Major | 9 | Should be fixed in the AR-01 package; otherwise record them as explicit residual risk |
| Minor | 4 | Clarity and traceability |

## 3. Findings

### 3.1 Blocking

**F2-B01 — Three inconsistent hierarchy definitions.**
- 03 §4: `Platform → Tenant → Business → Branch/Department → Users/Agents/Resources`. Branch and Department are one level, and users sit below them.
- AR-01 template: `Tenant → Business → Branch → Department → Resource`, with strict nesting.
- 13 §B: Branch and Department are both *optional*, with Department under Branch.
- 13 §C data model: has **no `branch` entity** and no `branch_id`. `department` hangs directly off `business`.
- SRS §5.1 lists "Branch / Department" as one entity.

*Needed:* one canonical definition that answers these questions:
- Is Branch a real entity in M1?
- Can a Department exist without a Branch?
- Are Departments nested?
- Which levels carry permissions?

**F2-B02 — Where users sit is contradictory.** 03 §4 places "Users" under Branch/Department. 13 §B says users are **global principals** with tenant membership. These imply different identity models and different isolation boundaries. *Needed:* state that principals are global and not owned by any tenant, and remove "Users" from the resource hierarchy in 03 §4.

**F2-B03 — Meaning of `membership.business_id = NULL` is undefined.** 13 §C makes `business_id` optional on membership.
- If NULL means "all businesses in the tenant", it contradicts 13 §B ("A user belonging to Business A does not thereby access Business B") and the deny-by-default rule in the AR-01 template, item 3.
- If it means "a tenant-level role without business data access", that must be said.

This is the most likely source of an implementation-level cross-business leak. *Needed:* explicit semantics, plus a negative test for each.

**F2-B04 — Tenant-owner and administrator powers over businesses are undefined.**
- The AR-01 template, item 2, requires "owner override rules". None exist.
- Can a tenant owner create a cross-business grant **for themselves**? If yes, "deny by default" is only one self-service step away. Self-granting needs separation (a second approver or an at-minimum audited, time-bound grant) or an explicit owner-accepted risk.
- The Business Administrator persona (PRD §3) also has no defined scope (one business or all businesses?).

**F2-B05 — No canonical role/permission matrix.** OD-003 and PRD §10 item 3 are open. EV-AR-01-03 requires a permission matrix with positive and negative examples, and none exists. The PRD personas (CEO, Business Admin, Program Manager, M&E Officer, Report Reviewer, Platform Operator, AI Agent) are not mapped to permissions, levels (tenant, business, department) or the actions they may approve.

**F2-B06 — Request-scope model is undecided: one business, or several?** SRS §3.1 requires "active tenant/business context" in the singular, and RLS designs usually bind one business per transaction. Several things are then undefined:
- tenant-wide dashboards or reports across businesses;
- the tenant owner's cross-business view;
- how a user chooses or switches the active tenant when they belong to several tenants.

This choice drives the RLS policy shape, the token or session design (auth/OIDC is also open, SRS §9) and the UX. It needs a decision before an ERD or RLS policies can be approved.

**F2-B07 — ADR-002 cannot be approved as written.**
- Its acceptance criteria are runtime tests, which cannot exist at M0. There is no M0-level acceptance, such as an approved design, invariants and a test specification.
- It has no evaluation criteria or trigger for the "high-isolation tier" alternative. That matters because the pilot domain is healthcare/NGO reporting (link to SE-04 data classification).
- Its status is "Proposed", with no decision date.

*Needed:* split the ADR into the M0 design decision (approvable now) and the M1 verification criteria (approved later).

### 3.2 Major

**F2-M01 — Composite FK coverage is incomplete.** 13 §C states composite FKs only for `department` and `agent_definition`. For `membership`, `workflow_run`, `approval_request`, `knowledge_document`, `kpi_result` and `audit_event` it lists scope keys without the constraint. A plain FK on `business_id` alone would allow a row with tenant A and business of tenant B. *Needed:* a rule that every business-scoped table uses `FOREIGN KEY (tenant_id, business_id) REFERENCES business (tenant_id, id)`, and the same pattern for children of department and agent.

**F2-M02 — Scope of platform-level and shared entities is undefined.** SRS §5.1 lists `LLMProvider/ModelPolicy`, `ToolConnection/SecretReference`, `Role/Permission` and `WorkflowDefinition` with no ownership level. *Needed:* an ownership matrix (platform, tenant, business, department) for every entity. This is required for EV-AR-01-02. Secret scope matters especially (TM-006): a tenant-scoped tool secret usable by every business would break business isolation.

**F2-M03 — RLS bypass paths are not decided.**
- 13 §C notes that "table owners and bypass roles require special scrutiny" but takes no decision.
- *Needed:* separate DB roles for migration/owner, API and worker; `FORCE ROW LEVEL SECURITY` on tenant tables; no `BYPASSRLS` on runtime roles; transaction-local context (`SET LOCAL` or `set_config(..., true)`); and fail-closed behaviour when context is unset.
- Each item is decided here and tested in M1 (TM-002).

**F2-M04 — NULL `business_id` rows are not handled in RLS.**
- Tenant-level rows exist, such as tenant-level audit events and memberships (see F2-B03).
- RLS predicates such as `business_id = current_setting(...)` silently exclude NULL rows, and predicates using `OR business_id IS NULL` may expose them.
- *Needed:* an explicit policy for tenant-level rows.

**F2-M05 — Isolation for logs and observability is missing from the architecture.** M0-AC-006 explicitly includes **logs**, and NFR-002 includes logs. 03 §4 covers the database, Redis, object storage, vectors and workflows, but **not logs, traces or metrics**. The PRD says Platform Operators have no ambient data access, yet logs often contain business data. *Needed:* a logging scope rule, redaction, and a rule for operator access to logs.

**F2-M06 — Object storage isolation relies on prefixes.** "Prefixes must carry verified scope" (03 §4) is a naming convention, not access control. *Needed:* state that every object access goes through an authorization check, that presigned URLs are short-lived and scoped to one object, and that no client receives listable bucket credentials.

**F2-M07 — Agent identity when no human is present.** ADR-003 caps an agent at the "delegator's effective ceiling". Several cases are undefined:
- For scheduled or triggered runs, whose ceiling applies?
- What happens to agents created by a user whose membership is later revoked?
- Is an agent's service identity scoped to one business?

This links to TM-003 and TM-017.

**F2-M08 — Authorization caches and revocation.** Redis key scoping is covered, but invalidating **cached authorization decisions** after a revocation is not (TM-017). *Needed:* a maximum staleness, or no caching of authorization decisions before side effects.

**F2-M09 — No isolation test matrix.** The AR-01 template has 5 scenarios, and ADR-002 lists the surfaces. *Needed:* a matrix of actor type × relationship × surface × expected result, with stable IDs for M1.
- Actor types: user, agent, worker, operator.
- Relationships: same business; same tenant, other business; other tenant; revoked; expired grant; delegated.
- Surfaces: API, DB, worker, cache, object storage, vector, logs.

This is the specification SE-02 asks for, and M1 tests will trace to it.

### 3.3 Minor

- **F2-N01:** 03 and 04 are labelled "Version 0.0.1", while the package baseline is v0.0.2-RC2. The version label for approval binding should be unambiguous.
- **F2-N02:** The ID strategy is not stated. 05 lists "enumerates business IDs" as an abuse case. *Needed:* non-sequential IDs (for example UUIDv4 or UUIDv7), with authorization still required regardless of ID secrecy.
- **F2-N03:** Lifecycle cases are undefined: moving a business to another tenant, tenant offboarding and deletion, and cascades. Either declare them "not supported in MVP" or define them, because composite keys make moves hard.
- **F2-N04:** The "ADR approval record" table in 04 duplicates the F2/M0-AC-015 decision record. Point it to the EV-PM-02-03/F2 record to avoid two sources of truth.

## 4. Decisions only the Project Owner can make (input to the AR-01 package)

These are product and governance choices, not technical facts. The AI must not decide them.

| # | Decision | Linked finding |
|---|---|---|
| D1 | Is Branch in scope for M1? Are Department and Branch nested, independent or both optional? | F2-B01 |
| D2 | Can one person belong to several tenants? How is the active tenant chosen? | F2-B02, F2-B06 |
| D3 | Does a tenant-level membership give any business data access? | F2-B03 |
| D4 | Can a tenant owner see all businesses by default, or only through explicit grants? Can they self-grant? | F2-B04 |
| D5 | Is a request scoped to exactly one business, or may tenant-wide views exist (in MVP)? | F2-B06 |
| D6 | Initial roles and their scope levels (PRD §10 item 3) | F2-B05 |
| D7 | Is a high-isolation tier (separate schema or database) needed for health-data tenants, and when? | F2-B07, SE-04 |

## 5. Recommended path to an F2 APPROVE (Option A)

1. The owner decides D1–D7. The AI drafts the options with trade-offs if asked.
2. AI-assisted drafting of the AR-01 package: EV-AR-01-01 canonical hierarchy ADR, EV-AR-01-02 ERD and ownership matrix, EV-AR-01-03 permission matrix with examples, and the isolation test matrix (F2-M09).
3. Revise 03 §4 and ADR-002 into new versions. RC2 originals stay unchanged.
4. **Independent reviewer, stage 1:** review the revised design while it is still cheap to change ([ToR](F2_AR-01_INDEPENDENT_REVIEWER_TOR_v0.1.md) §4).
5. Resolve the findings, then freeze the versions and hashes.
6. **Independent reviewer, stage 2:** decision on the exact hashes (EV-AR-01-04).
7. The owner records the F2 decision in the [EV-PM-02-03/F2 form](../pm-02/ev-pm-02-03/EV-PM-02-03_F2_ARCHITECTURE_DECISION_RECORD_v0.1.md), citing the independent decision.

## 6. Limitations

- Single-model analysis. No second-model challenge was run (Authority Register v0.2 §5, item 2).
- Desk review only. No runtime behaviour was verified, and none exists.
- The AI may miss issues or over-weight some. A finding here is a prompt for human judgement, not a verdict.
- Accountability for the F2 decision rests with the owner and the independent reviewer. It does not rest with this report.

**Status:** AI PRE-REVIEW COMPLETE / NOT EVIDENCE OF APPROVAL / AR-01 OPEN / PM-02 OPEN / M0 NO-GO.
