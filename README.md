# AI-BOS v1.0

AI Business Operating System (AI-BOS) is a planned Khmer-first platform for building and operating secure, permission-scoped teams of AI agents for business administration and reporting.

> **Current status:** M0 review-candidate documentation is assembled, but final M0 approval is **not granted**. The repository currently does not contain an executable frontend or backend and does not authorize implementation, deployment, or production use.

## Project Overview

AI-BOS is intended to let business owners:

1. Create a tenant and business workspace.
2. Describe their organization in natural language, with Khmer as the primary user experience.
3. Review proposed departments, agents, workflows, permissions, and integrations.
4. Approve agent definitions and risk-sensitive actions.
5. Run durable, auditable workflows through a lead orchestrator and specialized agents.
6. Produce source-referenced operational reports with deterministic KPI calculations and human approval.

The reference MVP workflow is **monthly operational reporting for Healthcare and NGO administration**. Development and testing must use synthetic or properly de-identified data unless additional privacy and security approval is granted.

## Vision and Design Principles

- **Khmer-first, multilingual-ready:** Khmer is the default; localization must support additional languages later.
- **Human-directed autonomy:** Agents operate within explicit autonomy and approval policies.
- **Risk-based control:** Sensitive actions require approval bound to the exact action and payload.
- **Tenant and business isolation:** Access controls apply across APIs, workers, databases, cache, files, knowledge retrieval, and logs.
- **Least privilege by default:** Agents, tools, and integrations receive only the minimum scoped permissions required.
- **Provider-independent AI:** Model access is routed through an abstraction and constrained by privacy, region, budget, and provider policies.
- **Durable, auditable execution:** Workflow state, identity, approvals, outcomes, and source lineage are persisted.
- **Deterministic business logic:** Authoritative KPI calculations and validations use testable code rather than LLM arithmetic.
- **Evidence over claims:** Features, controls, and milestones must be supported by executable tests and human review.
- **Modular before distributed:** The proposed architecture starts as a modular monolith with separate workers.

## Planned MVP Scope

### P0 capabilities

- Khmer-first authentication and business workspace onboarding.
- Tenant, business, membership, role, and permission enforcement.
- Business and agent configuration, versioning, and approval.
- Hierarchical agent definitions with scoped delegation.
- Provider-independent LLM gateway.
- Durable task and workflow execution.
- Exact-action human approval gates.
- CSV/XLSX or structured data ingestion.
- Schema validation and data-quality findings.
- Deterministic KPI calculation and source lineage.
- Khmer monthly-report drafts with missing-data disclosure.
- QA, human review, audit history, and a basic command-center dashboard.

### P1 capabilities, if capacity permits

- Permission-scoped retrieval-augmented generation (RAG).
- Basic provider routing and cost metering.
- A controlled scheduled workflow.
- DOCX/PDF report export.

### Explicit initial exclusions

- Autonomous clinical diagnosis, treatment, triage, or modification of patient-care records.
- Autonomous payments, bank transfers, or contract execution.
- Production use with identifiable patient data before formal approval.
- A full ERP, CRM, or accounting suite.
- Full microservices decomposition without measured justification.
- Unapproved automatic fallback to AI providers with incompatible data policies.

## Proposed Architecture

The architecture is documented in [03-SYSTEM-ARCHITECTURE.md](docs/governance/m0/rc2/docs/03-SYSTEM-ARCHITECTURE.md).

```text
Khmer Web UI
    |
    v
FastAPI application ---- Identity and authorization
    |
    +---- Lead orchestrator ---- Durable workflow/task runtime
    |                                  |
    |                                  +---- Secure tool gateway
    |                                  +---- Multi-LLM gateway
    |                                  +---- Permission-scoped RAG
    |
    +---- PostgreSQL -------- authoritative business data
    +---- Redis ------------- coordination/cache
    +---- Object storage ---- source documents and reports
    |
    +---- OpenAI / Anthropic / Google provider adapters
```

### Proposed technology baseline

| Area | Planned technology |
|---|---|
| Frontend | Next.js, React, TypeScript |
| API | Python, FastAPI |
| Primary data store | PostgreSQL |
| Cache/coordination | Redis |
| Knowledge retrieval | PostgreSQL + pgvector, pending benchmark |
| Object storage | S3-compatible storage, provider TBD |
| AI providers | OpenAI, Anthropic, and Google adapters |
| Execution | Dedicated worker process and a durable workflow mechanism |
| Local deployment | Docker Compose |

All architectural and technology decisions remain subject to the M0 review and ADR approval process.

## Repository Structure

```text
.
├── backend/                     # Reserved for the future backend application
├── frontend/                    # Reserved for the future web application
├── docs/
│   └── governance/
│       └── m0/
│           ├── rc2/             # M0 release-candidate documents
│           ├── evidence-management/
│           │   ├── evidence/    # Closure evidence slots by finding
│           │   ├── governance/  # Final gate and governance records
│           │   ├── source/      # Original RC2 source snapshots
│           │   └── templates/   # Evidence and closure templates
│           ├── M0-MILESTONE.md
│           ├── M0-GATE-ASSESSMENT.md
│           └── manifest.json
├── .gitignore
└── README.md
```

The [backend](backend/) and [frontend](frontend/) directories are currently placeholders.

## M0 Gate Status

The current M0 package contains:

- Product requirements and software requirements.
- A proposed system architecture and ADR set.
- Threat model and acceptance criteria.
- Traceability and multi-perspective review artifacts.
- An issue register with 25 open findings.
- A blocker-remediation plan and evidence tracker.
- Evidence, review, and closure templates.
- A Khmer localization review.
- Milestone and final-gate decision materials.

The latest documented assessment reports **6 blocker, 11 high, and 8 medium findings open**. Human sign-offs and implementation/test evidence remain unverified.

**Verdict: NO-GO for final M0 approval.**

Do not treat the presence of this documentation package as approval to start M1 or deploy the system. The next permitted work is to resolve the open blockers, conduct human reviews, record decisions, and collect sufficient closure evidence.

## Governance and Documentation Guide

Start with the M0 package overview:

- [M0 package README](docs/governance/m0/README.md)
- [M0 milestone charter](docs/governance/m0/M0-MILESTONE.md)
- [M0 gate assessment](docs/governance/m0/M0-GATE-ASSESSMENT.md)
- [Evidence-control package](docs/governance/m0/evidence-management/README.md)

Core design documents:

| Document | Purpose |
|---|---|
| [PRD](docs/governance/m0/rc2/docs/01-PRD.md) | Product scope, personas, journeys, and requirements |
| [SRS](docs/governance/m0/rc2/docs/02-SRS.md) | Technical requirements and quality attributes |
| [System Architecture](docs/governance/m0/rc2/docs/03-SYSTEM-ARCHITECTURE.md) | Components, trust boundaries, data flow, and deployment |
| [ADRs](docs/governance/m0/rc2/docs/04-ADR.md) | Proposed architectural decisions and trade-offs |
| [Threat Model](docs/governance/m0/rc2/docs/05-THREAT-MODEL.md) | Threats, mitigations, and validation needs |
| [Acceptance Criteria](docs/governance/m0/rc2/docs/06-ACCEPTANCE-CRITERIA.md) | M0 and MVP acceptance conditions |
| [Traceability and Review](docs/governance/m0/rc2/docs/07-TRACEABILITY-REVIEW-APPROVAL.md) | Requirement traceability and approval state |
| [Issue Register](docs/governance/m0/rc2/docs/09-ISSUE-REGISTER.csv) | Current findings and severity |
| [Remediation Plan](docs/governance/m0/rc2/docs/11-REMEDIATION-PLAN.md) | Planned resolution work |
| [Review Action Gate](docs/governance/m0/rc2/docs/17-REVIEW-ACTION-GATE.md) | Owner assignments and M0 decision conditions |
| [Owner Acknowledgement](docs/governance/m0/rc2/docs/18-PROJECT-OWNER-ACKNOWLEDGEMENT.md) | Current acknowledgement record |

## Working with Evidence

Before submitting or changing M0 evidence:

1. Read the Khmer evidence SOP:
   [M0-REMEDIATION-EVIDENCE-SOP_KH.md](docs/governance/m0/evidence-management/M0-REMEDIATION-EVIDENCE-SOP_KH.md).
2. Record actions and findings in the evidence tracker:
   [AI-BOS_M0_Evidence_Tracker_v0.1.1.xlsx](docs/governance/m0/evidence-management/AI-BOS_M0_Evidence_Tracker_v0.1.1.xlsx).
3. Use the closure templates in the [templates](docs/governance/m0/evidence-management/templates/) directory.
4. Place reviewed evidence in the corresponding folder under [evidence](docs/governance/m0/evidence-management/evidence/).
5. Preserve source references, reviewer identity, timestamps, and decision rationale.
6. Do not claim closure from an attached file alone; a qualified human reviewer must verify the evidence.
7. Record the final decision only on the authorized gate form:
   [M0-FINAL-GATE-DECISION.md](docs/governance/m0/evidence-management/governance/M0-FINAL-GATE-DECISION.md).

The existing hashes in the manifest files support integrity checks for the governance package. Do not modify manifest-listed baseline artifacts without updating and reviewing the relevant governance record.

## Local Development

There is no runnable application in the current repository snapshot:

- No package or dependency manifests are present.
- No database migrations or container configuration are present.
- No test commands or deployment procedures are defined.

Do not infer or publish setup commands until the approved implementation baseline is created. When development begins, this section must be updated with verified prerequisites, environment setup, migration, test, lint, build, and startup commands.

Never commit secrets. Use `.env.example` or another reviewed template for non-sensitive configuration names, while keeping real credentials in an approved secret manager or local untracked environment file.

## Security and Privacy Requirements

The implementation must enforce:

- Server-side tenant and business authorization.
- Transaction-scoped authorization context for pooled database connections.
- Revalidation of identity, membership, policy, and approval at execution time.
- Isolation in PostgreSQL, Redis, object storage, retrieval metadata, workflows, and logs.
- Permission filtering before knowledge content reaches an AI model.
- Schema validation and independent authorization of all model-generated tool arguments.
- Approval invalidation when action payload, destination, policy, or authorization changes.
- Idempotent and deduplicated handling of side effects.
- Secret redaction from logs and prompts.
- Immutable or append-only audit evidence where required.
- Synthetic or de-identified pilot data until privacy approval permits otherwise.

Report a suspected security or privacy problem through the project's designated private reporting channel before disclosing details publicly. The repository currently does not define that channel; it must be established before implementation or external testing begins.

## Quality and Acceptance

Before an implementation milestone is accepted, relevant automated and manual evidence must cover:

- Unit and integration tests.
- API contract validation.
- Cross-tenant and cross-business negative tests.
- Approval binding, expiry, revocation, and payload-mutation tests.
- Workflow crash recovery and duplicate-delivery tests.
- Deterministic KPI fixtures and independent expected values.
- Source-lineage and missing-data reporting.
- Retrieval and document-access control tests.
- Khmer Unicode, font, localization, date, and numeral behavior.
- Keyboard navigation, responsive behavior, and accessibility.
- Lint, type checks, dependency/security scans, and reproducible builds.

Security, tenant isolation, reliability, and review requirements are acceptance targets, not current achievements.

## Contributing

Until M0 is approved:

1. Read the M0 overview, issue register, and governing acceptance criteria.
2. Work only on explicitly assigned and reviewable M0 remediation tasks.
3. Keep governance source files, evidence, and templates consistent with their manifests.
4. Document assumptions and open decisions instead of silently resolving them.
5. Add evidence and reviewer decisions through the defined templates.
6. Do not mark a finding closed or a milestone passed without authorized verification.

After implementation starts, contributions must include focused tests, traceability to an approved requirement, and documentation for behavior, configuration, migrations, or operational changes.

## Roadmap

The documented milestone sequence includes:

```text
M0  Requirements and architecture approval
M1  Secure multi-tenant foundation
M2  Agent definitions and registry
M3  Durable workflow and approval runtime
M4  Integrations and multi-LLM gateway
M5  Knowledge and permission-scoped RAG
M6  Monthly reporting pilot
M7  Dashboard and command center
M8  Security, localization, and acceptance hardening
M9  Commercial and operational capabilities
M10 Production-readiness and deployment decision
```

Milestones after M0 are documented plans only and are not currently authorized.

## License

No project license is currently present. No usage, redistribution, or contribution rights should be assumed until a license and ownership policy are approved and added to the repository.
