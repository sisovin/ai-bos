# F2 / AR-01 — Owner Design Decisions Log v0.1

**Purpose:** Record the owner's answers to decisions D1–D7 from the [AI pre-review](F2_AR-01_AI_PRE-REVIEW_v0.1.md) §4. These answers are input to the AR-01 package (EV-AR-01-01..03).
**State:** ALL D1–D7 (INCLUDING D1-e/D1-f) DECIDED IN CHAT, RELAYED BY AI / NOT YET AUTHENTICATED / NOT APPROVED DESIGN
**Boundary:** These are design inputs. They are not an F2 approval and not AR-01 evidence. The AR-01 package that implements them still needs owner attestation and the independent F2 review (Option A). AR-01 OPEN / PM-02 OPEN / M0 NO-GO.

## D1 — Organization hierarchy (decided 2026-12-14, chat)

| Sub-decision | Owner choice | Source |
|---|---|---|
| D1-a | **Branch is in scope for M1.** | Owner chat message, 2026-12-14 |
| D1-b | **Branch and Department are nested, and both are optional.** | Owner chat message, 2026-12-14 |
| D1-c | **Flexible parent.** A Department sits under a Branch when one exists, otherwise directly under the Business. | Owner answer to AI clarification, 2026-12-14 |
| D1-d | **Sub-departments are allowed.** A Department may have a parent Department. | Owner answer to AI clarification, 2026-12-14 |

**Resulting canonical hierarchy (candidate for EV-AR-01-01):**

```text
Platform
  └── Tenant
       └── Business
            ├── Branch (optional, 0..n)
            │    └── Department (optional, 0..n, may nest)
            └── Department (optional, 0..n, may nest; no branch)
```

Principals (users) are **not** part of this tree. They connect to it through memberships and grants (see D2/D3, still open).

### Design consequences for the ERD (AI-derived; for the AR-01 package and the independent reviewer)

1. `branch (id, tenant_id, business_id, …)`: `UNIQUE (tenant_id, business_id, id)`; `FOREIGN KEY (tenant_id, business_id) → business (tenant_id, id)`.
2. `department (id, tenant_id, business_id, branch_id NULL, parent_department_id NULL, …)`:
   - `FOREIGN KEY (tenant_id, business_id) → business (tenant_id, id)`
   - `FOREIGN KEY (tenant_id, business_id, branch_id) → branch (tenant_id, business_id, id)`, which applies only when `branch_id` is set
   - `FOREIGN KEY (tenant_id, business_id, parent_department_id) → department (tenant_id, business_id, id)`
   - `UNIQUE (tenant_id, business_id, id)`
3. **NULL pitfall:** PostgreSQL's default `MATCH SIMPLE` skips a composite FK check when *any* column is NULL. Keep `branch_id` and `parent_department_id` in **separate** FKs, as above. Do not combine them into one, or a NULL `branch_id` would silently disable the parent check.
4. **Branch consistency rule:** a sub-department must have the same branch as its parent (`child.branch_id IS NOT DISTINCT FROM parent.branch_id`). A plain FK cannot express this. It needs a trigger or an equivalent constraint design, plus a negative test.
5. **Cycle prevention:** a department must not be its own ancestor. This needs a trigger, a closure table or a path column, plus a negative test.
6. **Moving a department or branch** changes who can see its data. Treat a move as a permission-relevant change, audit it, and include it in the isolation test matrix.

## D1-e / D1-f — Inheritance and depth (decided 2026-12-14, chat)

| Sub-decision | Owner choice | Source |
|---|---|---|
| D1-e | **Grants inherit downward only.** A role assignment on a Branch or parent Department also covers all of its sub-departments, with the same role. It never covers parents (upward) or siblings. | Owner chat message, 2026-12-14 (adopting the AI recommendation) |
| D1-f | **The maximum is 3 Department levels**, for example Department → sub-department → sub-sub-department. **Branch does not count as a level**, so the rule is the same with or without a branch. | Owner chat message and answer to AI clarification, 2026-12-14 |

**Note on the owner's source text:** the message appears to be output from another AI tool. It cited SAP BTP node inheritance and "15 or 20 levels" in other systems as comparisons. The AI has not verified these, and this record does not cite them. The owner adopted the conclusions.

**Design consequences (AI-derived):**
1. **Effective permission on a resource** = the union of roles from the principal's active assignments on that resource's node and on all of its ancestors (department chain → branch, if any → business). This is evaluated per request (D5).
2. **Negative tests:** an assignment on a sub-department does not cover its parent. An assignment on Department A does not cover sibling Department B. An assignment on Branch 1 does not cover Branch 2 or business-level departments that have no branch.
3. **Depth limit:** enforced at create/move time (reject a 4th level), with a negative test. Moving a subtree must re-check depth and is a permission-relevant change (D1 consequence 6).
4. **Inheritance widens access when sub-departments are created.** Creating or moving a department is audited, and only Business Admins (D6) may do it.

## D2 — Multi-tenant membership and active-tenant selection (decided 2026-12-14, chat)

| Sub-decision | Owner choice | Source |
|---|---|---|
| D2-a | **One person may be a member of several tenants** and may switch between them. | Owner chat message (pasted explanatory text), 2026-12-14 |
| D2-b | **"User picks, server binds."** The user chooses the tenant at login or through a "switch tenant" menu. The server checks membership, then issues a session/token bound to exactly one tenant. Switching re-issues the session. | Owner answer to AI clarification, 2026-12-14 |
| D2-c | **Rejected: the full precedence list** "token > path > header > subdomain > body". Client-supplied values never choose the tenant. | Same answer |

**Note on the owner's source text:** the pasted text cited an IETF multi-tenant SCIM draft and an SAP Build Process Automation example. The AI has **not verified** either source. This record cites neither. D2 rests on the owner's choice and on SRS §3.1 / TM-001.

### Design consequences (AI-derived; for the AR-01 package and the independent reviewer)

1. **Authoritative source:** the tenant comes from the server-issued session/token claim only. Any `tenant_id` in a path, header, subdomain or body is at most a hint. If it differs from the claim, the request is **denied**, not silently overridden. This needs a negative test.
2. **Switching:** the server re-checks membership in the target tenant and issues a new session/token. The old tenant-bound token stops working for the new tenant, so there is no cross-tenant reuse. The switch is audited (FR-022).
3. **Revocation:** removing a membership invalidates the sessions bound to that tenant within a defined maximum staleness (TM-017; links to F2-M08).
4. **Background jobs and agents:** the tenant is fixed when a job is created, from the creator's verified session, and cannot change. Membership is re-checked before side effects (SRS §3.1, TM-017).
5. **Principals are global identities.** A principal is not owned by any tenant, and membership rows link it to tenants. This resolves the identity side of **F2-B02**.
6. **Business context inside a tenant** (one business per request, or tenant-wide views) is still **D5**. D2 binds only the tenant.

## D3 — What tenant-level membership grants (decided 2026-12-14, chat)

| Sub-decision | Owner choice | Source |
|---|---|---|
| D3-a | **Tenant-level membership does not grant access to any business data.** It only records that the principal belongs to the tenant, and it sets the boundary. | Owner chat message, 2026-12-14 |
| D3-b | Membership is **necessary but not sufficient**. Access to specific business data also requires a separate, **scoped role assignment**. | Same message |
| D3-c | The membership record carries **no roles or permissions**. Roles are bound separately through scoped role assignments. | Same message |

**Note on the owner's source text:** the message cited SAP Leonardo IoT, SAP Build Process Automation and an IETF SCIM extension draft (including a direct quotation). The AI has **not verified** these sources, and this record does not cite them. D3 rests on the owner's decision and is consistent with 13 §B (deny by default).

### Design consequences (AI-derived; for the AR-01 package and the independent reviewer)

1. **`membership (principal_id, tenant_id, status, …)`**: no `business_id` and no role columns. This **removes the "optional `business_id`" ambiguity** in 13 §C and resolves **F2-B03**.
2. **`role_assignment (id, tenant_id, principal_id, role_id, scope_type, scope_id, granted_by, reason, granted_at, expires_at NULL, revoked_at NULL)`**:
   - `scope_type` ∈ {tenant, business, branch, department}, subject to D4/D6.
   - `FOREIGN KEY (tenant_id, principal_id) → membership (tenant_id, principal_id)`, so there is no assignment without membership.
   - The scope must belong to the same tenant. Enforce this with per-scope composite FKs, or a check plus a trigger, because a polymorphic `scope_id` cannot carry a plain FK.
3. **Authorization rule:** access = active membership **AND** an unexpired, unrevoked role assignment whose scope covers the resource (with downward-only inheritance per D1-e) **AND** the role permits the action.
4. **Revocation:** suspending or removing a membership makes all of the principal's assignments in that tenant ineffective at once (TM-017; maximum staleness per F2-M08).
5. **RLS:** the tenant predicate comes from the session (D2), and the business/branch/department predicate comes from the effective assignments. Rows must fail closed when no assignment matches.
6. **Open:** whether any **tenant-scope** role (for example a tenant owner or administrator) includes business **data** access, or only tenant-management functions, is **D4/D6**. D3 alone does not decide it.

## D4 — Tenant owner visibility and self-grant (decided 2026-12-14, chat)

| Sub-decision | Owner choice | Source |
|---|---|---|
| D4-a | **A tenant owner does not see all businesses by default.** "Tenant owner" is a label or tenant-scope role, and business data access needs an explicit scoped role assignment (consistent with D3). | Owner chat message, 2026-12-14 |
| D4-b | **Hybrid two-person rule for self-grants:** <br>• If the tenant has **two or more** admins, a self-grant onto a business needs **a second admin's approval**. <br>• If the requester is the **only** admin, a self-grant is allowed but must carry a **reason**, be **audited**, and **notify** the business's existing admins. | Owner answer to AI clarification, 2026-12-14 |
| D4-c | **Creating a business auto-assigns its creator** to that business, and the assignment is audited. | Same answer |

**Note on the owner's source text:** the message cited OpenText UCMDB and PostgreSQL object ownership as analogies. The AI has not verified the UCMDB description, and this record does not cite it.

### Design consequences (AI-derived; for the AR-01 package and the independent reviewer)

1. **Self-grant** means `role_assignment.principal_id = granted_by`. The system detects it; it does not rely on the UI.
2. **The two-person path** needs a pending-grant state (`REQUESTED → APPROVED/REJECTED/EXPIRED`). The approver must be a **different** principal with an admin assignment in the same tenant. Approvals expire.
3. **"Number of admins" is evaluated at request time**, counting active, unexpired tenant-admin assignments. Two attack paths need negative tests:
   - an admin revoking the other admins to drop the count to one, then self-granting;
   - two admins approving each other's self-grants (collusion; residual risk to record).
4. **Notification** to the business's existing admins cannot be suppressed by the requester. When the business has no other admin, the notification and audit record are still written.
5. **The creator auto-assignment** applies only to the business being created, and only for its creator. It cannot be used to obtain access to an existing business.
6. **Granting to others:** D4 covers *self*-grants. Whether an admin needs a second approver to grant access to **other** people is part of **D6** (roles and their powers).

## D5 — Business scope of a request in the MVP (decided 2026-12-14, chat)

| Sub-decision | Owner choice | Source |
|---|---|---|
| D5-a | **In the MVP, every data request is scoped to exactly one business.** The user selects the active business, and the server verifies it against the user's role assignments. | Owner chat message and answer to AI clarification, 2026-12-14 |
| D5-b | **No cross-business view at all in the MVP.** A summary or analytics layer across businesses is **deferred**. It may be added later only through a new, versioned ADR with its own isolation tests. | Owner answer to AI clarification, 2026-12-14 |

**Note on the owner's source text:** the message described SAP Build Process Automation "environments", process requests and a "Visibility Scenario" whose cross-environment setting is on by default. The AI has not verified these descriptions. They are not adopted: here "request" means every data-access request, and a business is not an SAP environment. A default-on cross-scope view would also contradict D3/D4.

### Design consequences (AI-derived; for the AR-01 package and the independent reviewer)

1. **Request context = (tenant from the session/token claim per D2) + (one active business).** If the user has no effective assignment on that business, the request is denied.
2. **RLS context** holds a single `tenant_id` and a single `business_id` per transaction. A request without a business context sees no business-scoped rows (fail-closed).
3. **The active business is chosen server-side.** If the business identifier is sent with the request, it is re-verified against assignments on every request and is never trusted on its own (as for the tenant in D2).
4. **Tenant-level screens** (tenant settings, member management) touch only tenant-scope tables and never business data.
5. **Background jobs and agents** carry one fixed business, set at creation, and re-check before side effects (SRS §3.1, TM-017).
6. **Deferred feature guard:** no endpoint, report or agent tool in the MVP may aggregate across businesses. Add a negative test so that this stays true.
7. **Pilot impact:** if an NGO's programs are modelled as separate businesses, the MVP cannot produce one consolidated cross-program report. That needs the deferred ADR, or programs modelled as branches/departments of one business (D1). This links to DO-01/DO-04 and should be confirmed with the domain owner.

## D6 — Initial MVP roles and scope levels (decided 2026-12-14, chat)

### D6 role set (owner accepted the AI-proposed table as written)

| Role | Scope level(s) | Main powers |
|---|---|---|
| Tenant Owner | tenant | Tenant settings; member management; appoints Tenant Admins (D6-a). Business data only through D4. |
| Tenant Admin | tenant | Manages members and role assignments **for others**. No business data access by default. |
| Business Admin | business | Manages assignments and settings within its business |
| Program / Operations Manager | business / branch / department | Runs and monitors workflows |
| Data / M&E Officer | business / branch / department | Data import, validation, KPI calculation |
| Report Reviewer | business | Approves or rejects reports, subject to D6-b |
| Viewer | business / branch / department | Read only |
| Platform Operator | platform | **No business data access** (PRD §3). Break-glass is deferred. |
| AI Agent | — | **Not a role.** A service identity with a permission ceiling (ADR-003). |

Source: owner answer "Accept as proposed" to AI clarification, 2026-12-14. Role names "Participant" and "Developer" in the owner's message were SAP examples. They are **not** AI-BOS roles.

### D6-a — Granting Tenant Admin (four-eyes, hybrid)

| Case | Rule |
|---|---|
| Tenant has **two or more** admins | Granting Tenant Admin needs **a second admin's approval** (four-eyes) |
| Tenant has **one** admin | That admin may grant Tenant Admin with a **reason**, an **audit** record and **notifications** to the new admin and to admin-visible members. This is how a single-owner tenant gets its second admin. |
| **All other roles** | One admin may grant them, with an **audit** record |

Source: owner chat message and answer to AI clarification ("Hybrid like D4"), 2026-12-14. Owner's stated reason: a Tenant Admin could otherwise create "shadow admins" and take over the tenant.

### D6-b — Report preparer ≠ reviewer, with a controlled exception

| Element | Rule |
|---|---|
| Default | The Report Reviewer **must be a different person** from the report preparer |
| Exception | Allowed **only when the business has a single staff member** |
| Exception condition 1 | An admin (or higher responsible person) approves a **segregation-of-duties exception** for that account |
| Exception condition 2 | The exception is **time-limited** and reviewed regularly. Owner's example period: **90 days**; the exact value is to be confirmed when the permission matrix is frozen. |
| Exception condition 3 | The exception approval and **every** prepare/review action under it are audited |

Source: owner chat message, 2026-12-14.

**Note on the owner's source text:** the role names cited (`Participant`, `Developer`, and process-automation administration) refer to SAP products. The AI has not verified these descriptions, and this record does not cite them.

### Design consequences (AI-derived; for the AR-01 package and the independent reviewer)

1. **Pending-grant workflow is shared by D4 and D6-a.** Use one `role_grant_request` state machine (`REQUESTED → APPROVED/REJECTED/EXPIRED`) for self-grants and Tenant Admin grants. The approver must be a different principal with an active admin assignment. The admin count is evaluated at request time.
2. **Shadow-admin path (D6-a):** test that the admin-reduction attack (revoke others → become sole admin → grant Tenant Admin to an accomplice without approval) is blocked or at least audited and notified. Collusion between two admins is a residual risk to record.
3. **The SoD exception (D6-b) is a stored, expiring record** (`sod_exception: business_id, principal_id, approved_by, reason, valid_from, valid_until, revoked_at`). Approval checks it at decision time, not only when the exception is created.
4. **"Single staff member" must be computable**, for example as the number of principals with any active assignment on the business. If a second person is assigned, the exception should end, or at least be flagged for review. This is an owner choice to confirm in the permission matrix.
5. **Residual risk:** in a one-person business the exception approver may be the same person (the sole owner). The exception then gives audit only, not independent review. Record this explicitly. It does not affect EV-PM-02-03, which concerns AI-BOS governance, not AI-BOS product users.
6. **Platform Operator** has no data role. Any future break-glass access needs its own ADR, approval and audit.
7. **Next step:** the detailed per-action permission matrix with positive and negative examples (EV-AR-01-03) is drafted from this role set.

## D7 — High-isolation tier for health data (decided 2026-12-14, chat)

| Sub-decision | Owner choice | Source |
|---|---|---|
| D7-a | **The MVP uses one shared PostgreSQL schema** for all tenants, with isolation through `tenant_id`/`business_id`, application authorization and RLS as defense in depth (ADR-002). | Owner answer to AI clarification, 2026-12-14 |
| D7-b | **Triggers that force a decision:** before **any** RESTRICTED data is onboarded, a separate isolation tier (schema-per-tenant or database-per-tenant) must be decided in a new ADR. The triggers are: identifiable health or personal data; a legal, regulatory or contractual requirement; or a customer requirement. | Same answer |

The other AI tool's text in the owner's message said it could not answer D7 for lack of context. D7 was then asked again with full context, and the owner chose the option above.

**Design consequences (AI-derived):**
1. This fits the existing bans: no identifiable health data in the pilot (SRS §5.2, 03 §8, ADR-008).
2. ADR-002 should record these triggers as its re-evaluation conditions. That answers part of **F2-B07** (the missing high-isolation trigger).
3. **SE-04 link:** the data-classification policy must state that a RESTRICTED class cannot be enabled for a tenant until the D7-b ADR is approved.
4. **Design for portability:** keep `tenant_id` on every tenant table and avoid cross-tenant joins and shared sequences, so that moving a tenant to its own schema or database later stays feasible.

## Status of D2–D7

| ID | Decision | Status |
|---|---|---|
| D2 | Multi-tenant membership for one person; active-tenant selection | **DECIDED** (chat; see above) |
| D3 | Does tenant-level membership give any business data access? | **DECIDED: No** (chat; see above) |
| D4 | Tenant owner default visibility and self-grant | **DECIDED: no default visibility; hybrid two-person self-grant** (chat; see above) |
| D5 | One business per request, or tenant-wide views in MVP | **DECIDED: one business per request; cross-business view deferred** (chat; see above) |
| D6 | Initial roles and scope levels | **DECIDED: 9-entry role set; four-eyes hybrid for Tenant Admin; SoD default with time-limited exception** (chat; see above) |
| D7 | High-isolation tier for health-data tenants | **DECIDED: shared schema in MVP; mandatory ADR trigger before RESTRICTED data** (chat; see above) |
| D1-e / D1-f | Inheritance and depth | **DECIDED: downward-only inheritance; max 3 Department levels** (chat; see above) |

## Effect on pre-review findings

- **F2-B01** (inconsistent hierarchy): **owner direction given.** It closes only when 03 §4, the AR-01 template interpretation, 13 §B/§C and the ERD are revised to this hierarchy and reviewed.
- **F2-B02** (where users sit): **owner direction given (D2 + D3).** Principals are global, membership is a boundary only, and access comes through scoped role assignments.
- **F2-B03** (`membership.business_id = NULL`): **owner direction given (D3).** Membership has no `business_id`, and business access comes only from scoped role assignments.
- **F2-B06** (request scope): **owner direction given (D2 + D5).** Each request has exactly one tenant and exactly one business, and there are no cross-business views in the MVP.
- **F2-B04** (tenant-owner powers): **owner direction given (D4).** There is no default visibility, and self-grants follow the hybrid two-person rule. Granting Tenant Admin to others follows D6-a.
- **F2-B05** (no role/permission matrix): **owner direction given (D6).** The role set and the grant/SoD rules are decided. It closes only when the per-action permission matrix (EV-AR-01-03) is drafted, attested and reviewed.
- **F2-B07** (ADR-002 not approvable): **partly addressed (D7).** The high-isolation triggers are decided. ADR-002 still needs splitting into an M0 design decision and M1 verification criteria.

## Authentication

Before the AR-01 package is frozen, the owner should confirm D1–D7 together in one authenticated GitHub comment that cites this file's commit and hash. Confirming them together avoids a separate attestation round for each decision.
