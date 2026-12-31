# ARCHITECTURE — Open RACI Manager

> **STATUS: APPROVED — Brian's DEVIN-022 ratification (2026-12-31); see docs/governance/M02_DOCUMENT_RATIFICATION_PACKETS.md (issue #10).** See `docs/decisions/`
> for ADRs.

## Overview

Open RACI Manager is a **modular monolith**: a single deployable
application composed of bounded modules with explicit interfaces.
This satisfies the governance requirement to avoid unnecessary
infrastructure complexity while preserving documented module
boundaries for future extraction or AI integration.

## Modules (draft boundaries)

| Module | Responsibility | Depends on |
|--------|----------------|------------|
| `api` | HTTP/RPC interface, request validation, versioning | authz, all domain modules |
| `authz` | Authentication context, server-side authorization | — |
| `raci-core` | Matrices, activities, assignments, versions | audit, authz |
| `import` | Spreadsheet parsing and ingestion | raci-core, matching |
| `matching` | Suggested-match generation and reconciliation | raci-core |
| `ownership` | Ownership transfer workflow and sign-off | raci-core, audit |
| `audit` | Immutable audit record append/query | — |
| `ai-gateway` | AI feature flags, recommendation pipeline | authz (disabled by default) |

Module rules:

1. Modules communicate through documented interfaces only.
2. No module may bypass `authz` for authorization decisions.
3. `ai-gateway` calls into domain modules only via the same
   interfaces as the API; AI cannot invoke publish or
   ownership-approval operations.
4. Cross-module data access is mediated by the owning module.

## Technology direction (draft — to be confirmed)

- Backend: modular monolith (language/framework TBD by Brian).
- Frontend: web application targeting WCAG 2.2 AA.
- Storage: relational database (specific TBD).
- API: versioned REST or equivalent; see `API_STANDARDS.md`.

## Security posture

- Server-side authorization enforced in `authz` for every operation.
- No secrets in the repository; synthetic test data only.
- Immutable audit trail for all mutations.
- AI features disabled by default and gated behind flags.

## Documentation requirements

- Every module must document its public interface.
- API contracts are versioned; breaking changes require a new
  version and an ADR.
- Architecture changes require an ADR before implementation.
