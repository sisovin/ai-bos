# AR-01 — Canonical Multi-Tenant Hierarchy & Access Rights

**Status: PROPOSED DESIGN — NOT APPROVED**  
**Source finding:** AR-01 | **Severity:** BLOCKER | **Owner role:** Architect + Product Owner

## សំណើរចនាសម្ព័ន្ធ
`Platform → Tenant (customer/account) → Business → Branch → Department → Resource`។ Users អាចជាសមាជិកនៃ tenant/business ច្រើន តាម grants ដែលកំណត់ជាក់លាក់; service/agent identity មាន effective permission ceiling ដាច់ដោយឡែក។

## ការសម្រេចចិត្តដែលត្រូវអនុម័ត
1. និយមន័យ Tenant, Business, Branch, Department និងប្រភេទ ownership។
2. Global user identity vs tenant-specific membership; role assignments per business; owner override rules។
3. Cross-business access: **deny by default**; អាចមាន explicit authorized grant ដែលមាន scope, reason, expiry និង audit trail។
4. Schema constraints: `tenant_id` គ្រប់ tenant-owned tables; `business_id` គ្រប់ business-owned tables; composite FK ដើម្បីទប់ស្កាត់ការភ្ជាប់ខុសម្ចាស់។
5. RLS: defense-in-depth; session context ត្រូវ scoped ក្នុង transaction និង tested with connection pooling។
6. Worker/cache/object/vector scopes: server-derived context និង reauthorization before side effects។

## Example acceptance scenarios (design-time)
| Case | Expected |
|---|---|
| User from tenant A queries tenant B resource ID | DENY |
| Business A staff requests Business B report | DENY unless explicit approved grant |
| Agent delegated beyond parent's ceiling | DENY |
| Background job executes after membership revoked | DENY / suspend |
| Pool reuses DB connection across tenants | Isolation preserved |

## Evidence Checklist
- [ ] EV-AR-01-01 Approved canonical hierarchy ADR + alternatives.
- [ ] EV-AR-01-02 Logical ERD, constraints and data ownership matrix.
- [ ] EV-AR-01-03 Permission matrix with positive/negative examples.
- [ ] EV-AR-01-04 Architect + Security review decisions, version, hash.

## M1 dependency
AR-01 មិនទាមទារឱ្យមាន source code នៅ M0 ទេ ប៉ុន្តែ design assumptions និង test cases សម្រាប់ M1 ត្រូវអនុម័តមុន implementation។

**Closure:** OPEN | **Reviewer:** __________ | **Decision:** PENDING | **Date:** __________
