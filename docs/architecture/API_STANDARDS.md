# API STANDARDS — Open RACI Manager

> **STATUS: DRAFT** — conventions proposed pending approval.

## Versioning

- APIs are versioned in the URL path: `/api/v1/...`.
- Breaking changes require a new major version (`/api/v2/...`).
- Minor, backward-compatible additions may ship within a version.
- Deprecated endpoints are announced at least one release in
  advance and documented in the changelog.

## Conventions

- JSON request/response bodies with `Content-Type: application/json`.
- RFC 7807 problem details (`application/problem+json`) for errors.
- Consistent field naming: `snake_case` in JSON.
- Pagination via `limit`/`cursor` parameters; responses include
  `next_cursor`.
- Timestamps in ISO 8601 UTC.
- Idempotency keys supported on all mutating endpoints.

## Authorization

- Every endpoint declares the required permission; enforcement
  is server-side in the `authz` module.
- Clients never receive authorization decisions they can bypass;
  UI hiding is cosmetic only.

## Documentation

- Each endpoint must be documented with request/response schemas.
- Contract tests validate documented schemas against actual
  responses (part of T2 integration testing).
