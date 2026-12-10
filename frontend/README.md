# AI-BOS Frontend

This directory is reserved for the AI-BOS Khmer-first web application.

> **Current status:** Planning only. No frontend source code, package manifest, test suite, design assets, or runnable application exists yet. M0 has not received final approval, so this directory does not authorize implementation or deployment.

For the product-level overview and current gate status, see the [root README](../README.md).

## Product Role

The frontend will provide the user experience for:

- Authentication and account access.
- Tenant and business workspace selection.
- Business description and proposed-organization review.
- Member and role administration.
- Agent creation, configuration, review, testing, and approval.
- Agent hierarchy and permission visualization.
- Workflow launch, progress, failure, review, and recovery states.
- Exact-action approval, rejection, and revision requests.
- Authorized data import and validation findings.
- Monthly report review with calculations and source references.
- A permission-scoped dashboard and command center.
- Khmer-first errors, notifications, audit views, and reports.

All authoritative authorization and business decisions remain on the backend. The frontend is not a security boundary.

## Proposed Technology

| Area | Planned baseline |
|---|---|
| Framework | Next.js |
| UI runtime | React |
| Language | TypeScript |
| Internationalization | Khmer (`km-KH`) default with message catalogs |
| API | Versioned, typed JSON contracts |
| Local runtime | Docker Compose with the backend stack |

Package choices, component libraries, state management, testing tools, and rendering strategy remain subject to approved frontend design and ADRs.

## Planned Application Areas

```text
src/
├── app/                  # Routes, layouts, metadata, and route-level loading/errors
├── components/           # Shared accessible UI components
├── features/
│   ├── auth/             # Sign-in and session UX
│   ├── onboarding/       # Tenant/business creation and description
│   ├── members/          # Membership and role administration
│   ├── agents/           # Agent registry, builder, hierarchy, and activation
│   ├── workflows/        # Runs, tasks, logs, recovery, and status
│   ├── approvals/        # Exact-action review and decisions
│   ├── data/             # Imports, provenance, and validation findings
│   ├── reports/          # KPI lineage, report drafts, and review
│   └── dashboard/        # Permission-scoped command center
├── lib/                  # Typed API client, formatting, validation, and utilities
├── i18n/                 # Khmer-first catalogs and locale configuration
└── test/                 # Shared test fixtures and utilities
```

This is a planning structure, not an implemented scaffold.

## Core User Journeys

### Business onboarding

1. Authenticate.
2. Create or select a tenant and business workspace.
3. Enter the business description in Khmer.
4. Review an editable proposed configuration.
5. Review owners, roles, agents, workflows, and permissions.
6. Submit the configuration for approval.
7. Show the recorded version and audit status without implying automatic activation.

### Agent configuration

1. Select a reviewed template or describe an agent.
2. Review role, instructions, input/output contract, tools, data scope, supervisor, and autonomy.
3. Resolve permission or provider-policy warnings.
4. Test only in an approved sandbox.
5. Request human approval.
6. Show activation only after an authoritative backend decision.

### Monthly reporting

1. Select an authorized business and reporting period.
2. Select an approved import or data source.
3. Show validation progress and missing/invalid findings.
4. Display deterministic KPI results and source lineage.
5. Clearly label generated narrative, verified facts, estimates, and missing data.
6. Let an authorized reviewer approve, reject, or request revision.
7. Show the approved artifact version, reviewer, and decision record.

## Khmer-First Requirements

The default locale is `km-KH`; English may be added later through localization catalogs.

Required behavior:

- Store and display Khmer Unicode without destructive normalization.
- Do not hard-code user-facing strings in components.
- Keep technical canonical timestamps in UTC while displaying `Asia/Phnom_Penh` with a clear timezone when relevant.
- Use reviewed date, numeral, currency, and plural conventions.
- Provide sufficient line height and font fallback for Khmer glyphs.
- Test composition from Khmer input methods and search behavior.
- Keep labels understandable; an English technical term may be shown in parentheses when useful.
- Localize validation, API errors, workflow states, security denials, approvals, and file-processing messages.
- Never use color alone to communicate success, failure, warning, or approval state.

The current terminology and checklist are in the [Khmer Localization Standard](../docs/governance/m0/rc2/docs/15-KHMER-LOCALIZATION-REVIEW.md). Proposed translations remain pending reviewer approval.

## Accessibility Requirements

P0 experiences must support:

- Full keyboard navigation and visible focus.
- Semantic landmarks, headings, buttons, links, labels, tables, and forms.
- Accessible names and status announcements.
- Clear focus after route transitions, modal close, validation, and dynamic updates.
- Sufficient contrast and non-color status cues.
- Text zoom and responsive reflow.
- Mobile touch targets and viewport behavior.
- Screen-reader-friendly approval and error summaries.
- Reduced-motion preferences for nonessential animation.
- Accessible file-upload and progress states.

Accessibility checks are release evidence, not a visual-review-only claim.

## Client Security Boundary

The frontend must:

- Treat every API response and rendered value as untrusted.
- Use framework-safe output encoding; avoid raw HTML and unsafe markup.
- Keep secrets and provider credentials out of browser code and bundles.
- Use secure, approved session handling rather than custom client-side token storage.
- Send no client value as authoritative tenant or authorization state.
- Hide controls only for UX; rely on backend authorization for enforcement.
- Protect authenticated requests from XSS and CSRF according to the approved session design.
- Apply a restrictive Content Security Policy and approved security headers at deployment.
- Validate file selection for early feedback, while requiring authoritative backend content validation.
- Avoid logging prompts, report data, uploads, session identifiers, or authorization details.
- Re-fetch permissions and workflow state when visibility or authorization may have changed.

If an API denial, expired session, revoked approval, or stale membership conflicts with cached UI state, the frontend must render the backend-authoritative result and a localized recovery action.

## Data and State Presentation

The interface must distinguish:

| State | Presentation requirement |
|---|---|
| Verified source value | Link to source/provenance and calculation version |
| Deterministic calculation | Show formula/rule version and inputs as permitted |
| Generated analysis | Explicitly label as AI-generated analysis |
| Estimate | Label uncertainty and basis |
| Missing value | Show missing; do not invent or substitute silently |
| Invalid value | Show validation finding and affected source |
| Pending approval | Identify the exact requested action |
| Approved action | Show approver and versioned decision context |
| Failed task | Show safe recovery guidance and correlation reference |

The dashboard must not mix facts, estimates, AI inference, or incomplete data without clear labeling and permission checks.

## Workflow and Approval UX

Approval screens must display, before decision:

- Requesting actor or execution identity.
- Tenant and business.
- Action and target.
- Canonicalized action details or a user-readable, integrity-preserved summary.
- Risk classification.
- Policy version.
- Expiry.
- Relevant authorization and scope.
- Current request status.

If the action changes after display or before execution, the backend must invalidate or reject the approval. The UI must show this as a new-review requirement rather than replaying the previous decision.

## API and Error Handling

The frontend must:

- Consume versioned, typed API contracts.
- Keep environment-specific API configuration out of source control.
- Distinguish validation, authentication, authorization, conflict, unavailable, and unknown failures.
- Not expose backend stack traces or raw provider errors.
- Support request correlation IDs for support without displaying sensitive logs.
- Prevent duplicate form submission where practical and rely on backend idempotency.
- Invalidate cached data after mutations and approval decisions.
- Reconcile asynchronous workflow updates without assuming that a single poll succeeded.
- Provide explicit refresh/retry behavior and never convert failure into a successful-looking state.

## Testing Requirements

Before enabling a frontend milestone, retain evidence for:

- Component and state-transition tests.
- API contract and error-state tests.
- Type checking and production builds.
- Keyboard-only navigation.
- Screen-reader labels and announcements.
- Desktop and mobile layout.
- Khmer glyph, wrapping, font fallback, and input-method behavior.
- Permission-scoped navigation and cross-business negative E2E tests.
- Approval action summary and payload-change handling.
- Data provenance and source/missing/inference labeling.
- Workflow restart, stale state, failure, and retry UX.
- Session expiry and revoked-access behavior.
- Browser security checks, including output encoding, CSP, cookies, and unsafe external URLs.
- DOCX/PDF Khmer rendering if export enters scope.

For each result, retain the requirement ID, build, environment, command/procedure, expected and actual result, status, artifact, reviewer, and date.

## Configuration and Secrets

Future local configuration should use a reviewed public-safe `.env.example`. The browser may receive only intentionally public settings, such as the API base URL and non-sensitive feature flags.

Never place:

- AI provider keys.
- Database credentials.
- Session signing secrets.
- Private keys.
- Admin tokens.
- Production identifiers that are considered sensitive.

in frontend environment variables or bundled code. Variables exposed to a browser are not secret.

## Local Development

No setup or run command is published yet because no approved frontend implementation exists. This section must be completed later with verified:

1. Supported Node.js and package-manager versions.
2. Lockfile and dependency installation command.
3. Public-safe environment template.
4. Development startup and backend connection steps.
5. Lint, type-check, unit/component, and E2E commands.
6. Production build and preview commands.
7. Browser/test matrix and Khmer font requirements.
8. Accessibility and localization review procedure.

## Definition of Done

A frontend change is not complete until:

- It is traceable to an approved requirement or remediation item.
- Khmer strings use the localization system.
- Keyboard, responsive, and assistive-technology behavior is verified.
- Backend denials, failures, and stale states are handled explicitly.
- Facts, generated analysis, estimates, and missing values remain distinguishable.
- Permission-dependent screens have negative authorization E2E coverage.
- Secrets and sensitive data are absent from client bundles and logs.
- Focused tests and production build pass with retained evidence.
- Required Khmer, UX, security, QA, and product reviews are recorded.

## Governance References

- [Product Requirements](../docs/governance/m0/rc2/docs/01-PRD.md)
- [Software Requirements](../docs/governance/m0/rc2/docs/02-SRS.md)
- [System Architecture](../docs/governance/m0/rc2/docs/03-SYSTEM-ARCHITECTURE.md)
- [Threat Model](../docs/governance/m0/rc2/docs/05-THREAT-MODEL.md)
- [Acceptance Criteria](../docs/governance/m0/rc2/docs/06-ACCEPTANCE-CRITERIA.md)
- [Khmer Localization Standard](../docs/governance/m0/rc2/docs/15-KHMER-LOCALIZATION-REVIEW.md)
- [Review Action Gate](../docs/governance/m0/rc2/docs/17-REVIEW-ACTION-GATE.md)
