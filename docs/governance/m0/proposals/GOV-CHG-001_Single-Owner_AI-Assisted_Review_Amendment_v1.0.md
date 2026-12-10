# GOV-CHG-001 — Single-Owner, AI-Assisted M0 Review Amendment

**Status:** PROPOSED / NOT APPROVED  
**Owner:** Chieng Sisovin (one human Project Owner)  
**Prepared:** 10 December 2026  
**Related framework:** `AI-BOS_Multi-AI_Collaboration_Governance_Framework_v1.0.md`  
**Related issue:** https://github.com/sisovin/ai-bos/issues/2

## Problem and decision sought

The M0 acceptance baseline requires identified specialist reviewers under `M0-AC-014–018` and issue `PM-02`. The project is currently led by one human, who will use ChatGPT, Gemini, Claude and GitHub Copilot for five **AI-assisted** review perspectives. It would be inaccurate to record these perspectives as five independent human approvals.

**Requested owner decision:** may five review functions be performed by the sole owner with AI-generated challenge and role-specific records, subject to transparent disclosure of non-independence, without claiming independent professional certification? If accepted, specify which categories still require independent qualified review, which conditions remain blocking, and exactly how the original acceptance tests are revised.

## Requirement-by-requirement impact

| Source criterion | Existing expectation | Proposed alternative (not yet approved) | Remaining condition |
|---|---|---|---|
| M0-AC-014 | Product Owner approves PRD/SRS/scope | Sole owner explicitly reviews and signs PRD/SRS/scope | Exact versions, dated decision, coverage |
| M0-AC-015 | Principal Architect reviews architecture/ADRs | Sole owner records architecture decision informed by multiple AI critiques | Critical technical uncertainties require qualified review or remain blocked |
| M0-AC-016 | Security/Privacy reviewer approves threat model or records blockers | Sole owner records a risk decision informed by specialist AI challenges | **No claim of independent security audit; unresolved critical risks block GO** |
| M0-AC-017 | Domain/M&E reviewer validates KPI and workflow | Sole owner performs public-health domain validation with deterministic reference data | Approved dictionary, source lineage, golden fixture checks |
| M0-AC-018 | Khmer reviewer validates terminology/localization | Sole owner documents Khmer linguistic review and UAT evidence | Specific glossary and rendering test artifact |
| PM-02 | Name reviewers, confirm authority and conflict handling | One named owner; each review function recorded separately with `independence: single-owner` | Formal acceptance of revised governance model, including limitations |

## Non-waivable constraints

No provider egress of restricted health data without approved privacy/security controls; no anonymous or fabricated human approvals; no implicit acceptance of critical risk; no source-of-truth edits without provenance; no M1 work from this draft; no claims that AI consensus substitutes for independent audit or executed tests.

## Proposed acceptance checks for amendment

1. Owner identity and governance authority documented.
2. Five function-specific review records exist and disclose that a single human performed them.
3. AI systems and model versions are labelled only where actual outputs are available.
4. Unreviewed, unqualified or critical controls remain `BLOCKED` rather than `PASS`.
5. Security/privacy concerns needing qualified independence are explicitly registered with owner and due date.
6. Original M0 criteria, new interpretation, rationale, risk acceptance and effective date are traceable.
7. Change does not retroactively close the six blockers or authorize M1.

## Decision record — blank

- [ ] APPROVE proposed amendment with explicit limitations
- [ ] REQUEST REVISIONS
- [ ] REJECT

**Exact artifact version / SHA-256:** `PENDING`  
**Owner decision reference and date:** `PENDING`  
**Independent qualified review requirement / unresolved risks:** `PENDING`  
**Authorized effect (which M0 criteria change):** `PENDING`  
**Reviewer signature:** `PENDING`

**Current decision:** NO APPROVAL RECORDED. M0 remains NO-GO.
