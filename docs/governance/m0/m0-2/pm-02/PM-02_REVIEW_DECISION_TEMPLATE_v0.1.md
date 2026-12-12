# PM-02 — Individual Human Review / Evidence Attestation Template v0.1

**Use:** Copy one record per function F1/F2/F3/F4/F5, then fill actual facts. This file is an **UNSIGNED BLANK TEMPLATE**.

## A. Review identity and independence

- Finding / workstream ID: `PM-02` / ____________________
- Review function (F1–F5): ____________________
- Human reviewer: Chieng Sisovin (confirm identity at decision)
- Reviewer's project role and authority source: ____________________
- Source of authenticated signature (GitHub review/comment, signed document): ____________________
- Preparation time / decision time and timezone: ____________________
- Author and reviewer same person? [ ] Yes [ ] No (provide evidence)
- Declared structural independence: `SINGLE_OWNER_AI_ASSISTED_NOT_INDEPENDENT`
- Additional conflict of interest and mitigation: ____________________
- Qualified independent review required? [ ] Yes [ ] No [ ] Unresolved
- If required: reviewer identity / evidence or `BLOCKED_EXTERNAL_ASSURANCE_REQUIRED`: ____________________

## B. Exact reviewed scope and evidence

| Property | Exact value |
|---|---|
| Source requirement / issue / M0-AC | ____________________ |
| Artifact path / URI | ____________________ |
| Version / Git commit SHA | ____________________ |
| SHA-256 of exact bytes | ____________________ |
| Exact bytes | ____________________ |
| Independent SHA-256 recomputation tool, command and result | ____________________ |
| Test ID / command / environment | ____________________ or NOT RUN |
| Expected vs actual test result | ____________________ or NOT RUN |
| AI systems actually used and model/version (if verifiable) | ____________________ or NOT INVOKED |
| Challenge/dissent and unresolved risks | ____________________ |
| Security / privacy / data classification boundary | ____________________ |

## C. Human decision

Select exactly one and cite the exact action:
- [ ] APPROVE within explicitly stated scope and limitations
- [ ] REQUIRE CHANGES
- [ ] REJECT
- [ ] BLOCKED (including external qualified review needed)
- [ ] DEFER (only when allowed by policy; owner, due date, reason, accepted residual risk required)

- Decision rationale: ____________________
- Conditions, prohibited follow-up actions and due date: ____________________
- Exact decision scope / document hashes approved: ____________________
- Authenticated human decision URL / signed artifact: ____________________
- Independent checker identity (if any): ____________________
- Expiry/re-review trigger: ____________________
- Evidence register row IDs: ____________________

## D. No false closure declaration

This form **does not** close a blocker, approve a milestone, grant new model/tool permissions or authorize sensitive health data transfer. A human must make a **separate** finding-level PM-02 closure decision after checks G1–G3 in the [Evidence Protocol](PM-02_EVIDENCE_AND_GATE_PROTOCOL_v0.1.md).

**Status when blank:** PENDING / NOT SIGNED / NOT EVIDENCE / M0 NO-GO.
