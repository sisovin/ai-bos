# AI-BOS — AI Business Operating System

**Repository status:** M0 Requirements & Architecture review / implementation not verified  
**Current M0 baseline:** v0.0.2-RC2 Owner-Acknowledged  
**Current gate:** NO-GO for final M0 approval; M1 is not authorized.

## Repository layout

| Path | Purpose | Current archive status |
|---|---|---|
| `backend/` | Python/FastAPI backend | Scaffold only; no application source included |
| `frontend/` | Next.js/React/TypeScript frontend | Scaffold only; no application source included |
| `infra/` | Docker, deployment and infrastructure configuration | Scaffold only |
| `scripts/` | Development and maintenance scripts | Scaffold only |
| `tests/` | Unit, integration and end-to-end tests | Scaffold only |
| `docs/governance/m0/` | M0 requirements, RC2 baseline and evidence management | Documentation package present |

## Integrity manifests

- `MANIFEST_SHA256.json` covers all files in this archive except itself.
- `docs/governance/m0/manifest.json` covers the complete M0 governance subtree except itself.
- `docs/governance/m0/evidence-management/MANIFEST_SHA256.json` covers the Evidence Management subtree except itself.

## M0 governance

Start at `docs/governance/m0/README.md`.

- `docs/governance/m0/rc2/docs/` contains the 18 RC2 source/review documents.
- `docs/governance/m0/evidence-management/` contains the remediation SOP, tracker, templates, source snapshots, evidence drop folders and final decision form.
- `docs/governance/m0/manifest.json` is the package-level SHA-256 manifest.
- `docs/governance/m0/M0-AUDIT-REPORT_v0.4.md` records the ZIP audit and known gaps.
- `docs/governance/m0/evidence-management/governance/M0-ACCEPTANCE-SEQUENCING-ERRATUM.md` clarifies the AC-020 final-decision sequence; human acknowledgement is pending.

## Important

This archive is a governance/documentation integration package with empty application scaffold directories. It is **not** a complete application source backup. It contains no verified backend/frontend implementation, database migrations, environment configuration, runtime test results or deployment artifacts.

Do not start M1 until M0 blockers, required evidence, human reviews and the final owner decision are completed and recorded.
