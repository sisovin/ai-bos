# 04 — Architecture Decision Records (ADR)

**Version:** 0.0.1 | **Status:** Proposed for Review; not approved

> គោលការណ៍ ១៤ ចំណុចត្រូវបានម្ចាស់គម្រោងអនុម័តកម្រិតទិសដៅរួចហើយ។ ADR ខាងក្រោមបម្លែងគោលការណ៍ទាំងនោះទៅជាជម្រើសបច្ចេកទេសលម្អិត។ ADR ទាំងនេះមិនទាន់ត្រូវបានអនុម័តទេ។

## ADR-001 — Modular Monolith + Dedicated Workers

- **Status:** Proposed.
- **Context:** MVP ត្រូវការល្បឿនអភិវឌ្ឍ និងព្រំដែន module ច្បាស់ ដោយមិនបង្កើត distributed-system complexity មុនពេលចាំបាច់។
- **Decision proposal:** ចាប់ផ្តើមជា modular FastAPI application និង worker process ដាច់ដោយឡែក; កំណត់ module boundaries និង API contracts; extract service ពេលមាន evidence ពី scale, isolation ឬ release needs។
- **Alternatives:** Full microservices; serverless-first.
- **Trade-offs:** ងាយអភិវឌ្ឍ/តេស្ត ប៉ុន្តែត្រូវរក្សា module boundaries និង avoid shared-database coupling.
- **Acceptance:** modules have defined ownership/interfaces; worker can scale separately; no circular imports; integration tests cover module boundaries.
- **Rollback:** revert module extraction; retain stable modular interfaces.

## ADR-002 — Multi-Tenant Isolation with Layered Enforcement

- **Status:** Proposed.
- **Context:** Platform មាន tenant និង business ច្រើន; data leakage ជា critical risk។
- **Decision proposal:** Shared PostgreSQL cluster/schema with `tenant_id` and `business_id`, server-side authorization, composite constraints, and PostgreSQL RLS as defense-in-depth; separate schemas/databases can be reconsidered for high-isolation tiers.
- **Alternatives:** Database-per-tenant; schema-per-tenant; application-only filters.
- **Trade-offs:** Shared model reduces operational overhead but requires rigorous RLS/pool tests and strict data access patterns.
- **Acceptance:** cross-tenant negative tests cover API, DB, worker, cache, object store and RAG; RLS context cannot leak across pooled connections.
- **Rollback:** disable affected feature/route; restore previous migration snapshot; no weakening of tenant controls as a rollback.

## ADR-003 — Hierarchical Agents with Capability-Scoped Delegation

- **Status:** Proposed.
- **Context:** Business owners configure managers, supervisors and specialist agents.
- **Decision proposal:** Lead Orchestrator delegates tasks through typed contracts; every agent has versioned role, capability set, data scope and tool allowlist; child agent permissions cannot exceed the delegator's effective ceiling.
- **Alternatives:** Flat peer swarm; unrestricted manager hierarchy; single agent with tools.
- **Trade-offs:** Hierarchy improves accountability but can add latency and coordination cost.
- **Acceptance:** tests prove unauthorized delegation and tool access are denied; execution lineage records parent/child task IDs.
- **Rollback:** disable delegation for affected agent; route tasks to human/manual workflow.

## ADR-004 — Provider-Independent Multi-LLM Gateway

- **Status:** Proposed.
- **Context:** Support OpenAI, Claude and Gemini while controlling cost, privacy and availability.
- **Decision proposal:** Common internal request/response contract with provider adapters; policy-based routing; manual selection; fallback only among pre-approved providers compatible with data policy.
- **Alternatives:** Single-provider integration; direct provider calls from agents; unrestricted automatic fallback.
- **Trade-offs:** Portability and control versus adapter maintenance and capability differences.
- **Acceptance:** contract tests for adapters; provider allowlist enforced; budget and data classification checked before egress; failure tests confirm no unauthorized fallback.
- **Rollback:** pin traffic to a known-good approved provider or disable provider calls.

## ADR-005 — Durable Workflow State and Exact-Action Approval

- **Status:** Proposed; workflow engine selection open.
- **Context:** Workflows must survive worker restarts and sensitive actions must require human approval.
- **Decision proposal:** Durable state machine with idempotency/deduplication; approval binds to exact action payload digest, destination, business, actor and policy version. Select engine after prototype/operational evaluation.
- **Alternatives:** In-memory task queue only; custom database state machine; managed durable workflow product.
- **Trade-offs:** Durability increases complexity; engine choice affects operational burden.
- **Acceptance:** crash/restart, duplicate delivery, approval expiry, payload mutation and revocation tests pass.
- **Rollback:** pause affected workflows and reconcile from durable state; never blindly replay external side effects.

## ADR-006 — Permission-Scoped RAG and Separate Agent Memory

- **Status:** Proposed.
- **Context:** Agents need business-specific knowledge without cross-tenant disclosure.
- **Decision proposal:** Permission filtering before retrieval and again before model egress; document ACL/version metadata; separate short-term task context, persistent agent memory and authoritative records.
- **Alternatives:** Shared unfiltered vector index; tenant-only filter; memory stored as free-form prompt history.
- **Trade-offs:** Fine-grained ACLs add indexing/query complexity but are required for secure retrieval.
- **Acceptance:** adversarial retrieval tests prove unauthorized chunks never enter model context; revocation and document version tests pass.
- **Rollback:** disable RAG for affected scope and fall back to approved manual source access.

## ADR-007 — Khmer-First Internationalization

- **Status:** Proposed.
- **Context:** Khmer is the primary platform language; English may be added later.
- **Decision proposal:** Use an i18n message catalog, Khmer default locale, Unicode-safe storage/rendering, and locale-aware date/number formatting; keep canonical timestamps in UTC and render in Asia/Phnom_Penh.
- **Alternatives:** Hard-coded Khmer strings; Khmer-only implementation without i18n.
- **Trade-offs:** i18n setup costs more initially but avoids later rewrite.
- **Acceptance:** all P0 screens and messages reviewed by Khmer reviewer; desktop/mobile glyph rendering and input normalization tests pass.
- **Rollback:** retain message catalogs and revert only affected UI release; never transform stored source text destructively.

## ADR-008 — Healthcare & NGO Monthly Reporting as MVP Reference Workflow

- **Status:** Proposed.
- **Context:** Need one measurable pilot to validate generic AI-BOS capabilities.
- **Decision proposal:** Use synthetic/de-identified administrative/program data to collect, validate, calculate KPIs, draft Khmer reports, run QA and require human approval.
- **Alternatives:** Retail pilot; professional services pilot; broad multi-industry MVP.
- **Trade-offs:** Focused validation provides measurable scope but does not prove suitability for every sector.
- **Acceptance:** two reference datasets, expected KPI outputs, source lineage, missing-data disclosure, report QA and human sign-off.
- **Rollback:** disable automated report generation; preserve data and allow manual reporting.

## ADR approval record

| ADR | Reviewer | Decision | Date | Notes |
|---|---|---|---|---|
| ADR-001 | Pending | Pending | — | — |
| ADR-002 | Pending | Pending | — | — |
| ADR-003 | Pending | Pending | — | — |
| ADR-004 | Pending | Pending | — | — |
| ADR-005 | Pending | Pending | — | — |
| ADR-006 | Pending | Pending | — | — |
| ADR-007 | Pending | Pending | — | — |
| ADR-008 | Pending | Pending | — | — |
