# API CONTRACT SPECIFICATION — M02 (PROPOSED)

> **STATUS: PROPOSED — pending Brian's approval.**
> Versioned per API_STANDARDS.md (`/api/v1/`). No endpoints implemented.

## Conventions (all endpoints)

- JSON bodies; `application/problem+json` errors (RFC 7807).
- Auth: session cookie or bearer token; `Principal` resolved
  server-side per request.
- Mutations accept `Idempotency-Key` header; safe to retry.
- Lists: `?limit=` (default 50, max 200) + `?cursor=`; response
  `{ items: [...], next_cursor }`.
- Timestamps ISO 8601 UTC; concurrent edits use `If-Match`/etag or
  `expected_version` field → 409 on mismatch (PR-20).
- Every mutation returns/records audit event.

## Endpoint map

### AuthN (`/api/v1/auth`)

| Method & path | Purpose | Authz |
|---------------|---------|-------|
| POST /login | Authenticate (OIDC redirect or local) | public |
| POST /logout | Revoke session | any |
| GET /me | Current principal (roles, grants, prefs) | any |

### Users & permissions (`/api/v1/users`, `/api/v1/permissions`)

| Method & path | Purpose | Authz |
|---------------|---------|-------|
| GET /users | List users | U01 |
| POST /users | Create user | U01 |
| PATCH /users/{id} | Update/status | U01 |
| POST /users/{id}/roles | Grant role | U01 |
| GET/POST/DELETE /signatory-grants | Manage signatory grants | U01 (or delegated grant-admin — TBD) |

### RACI matrices (`/api/v1/matrices`)

| Method & path | Purpose | Authz |
|---------------|---------|-------|
| GET /matrices | List (scoped) | all roles |
| POST /matrices | Create | U01, U04(draft) |
| GET /matrices/{id} | Detail + rows | per visibility rules |
| PATCH /matrices/{id} | Update draft | U01, U04(own) |
| POST /matrices/{id}/lock | Lock/unlock | U01 |

### Draft revisions & versions (`/api/v1/matrices/{id}/...`)

| Method & path | Purpose | Authz |
|---------------|---------|-------|
| POST /drafts | Create draft revision | U01, U04 |
| GET /drafts/{did} | Read draft | owner/U01 |
| POST /drafts/{did}/publish | Publish version | U01 |
| GET /versions | List published versions | all roles |
| GET /versions/{vid} | Immutable snapshot | all roles |
| GET /versions/{a}/compare/{b} | Diff | U01, U02 |

Rows/assignments nested under drafts: `POST /drafts/{did}/rows`,
`PATCH /rows/{rid}`, `PUT /rows/{rid}/assignments` — same authz.

### Spreadsheet (`/api/v1/imports`, `/api/v1/exports`)

| Method & path | Purpose | Authz |
|---------------|---------|-------|
| POST /imports | Upload file (multipart) → job | U01 |
| GET /imports/{jid} | Job status + error_report | U01 |
| GET /imports/{jid}/proposals | Match proposals | U01 |
| POST /proposals/{pid}/confirm | Confirm match | U01 |
| POST /proposals/{pid}/reject | Reject match | U01 |
| GET /templates/{kind} | Download template (xlsx/ods, wide/compact) | all roles |
| POST /exports | Request export job | U01, U02 |
| GET /exports/{eid}/download | Download file | requester/U01 |

### Reconciliation (`/api/v1/imports/{jid}/reconciliation`)

| Method & path | Purpose | Authz |
|---------------|---------|-------|
| GET /reconciliation | List items | U01 |
| POST /items/{iid}/resolve | Accept/reject/manual | U01 |

### Ownership (`/api/v1/transfers`)

| Method & path | Purpose | Authz |
|---------------|---------|-------|
| POST /transfers | Propose transfer | U01, U04 |
| GET /transfers | List | scoped |
| GET /transfers/{tid} | Detail + signatures | parties/U01 |
| POST /transfers/{tid}/submit | Submit | proposer |
| POST /transfers/{tid}/route | Route to signatories | U01 |
| POST /transfers/{tid}/sign | Record signature | **designated signatory only** |
| POST /transfers/{tid}/cancel | Cancel | proposer/U01 |
| POST /admin-reassignments | Controlled reassignment | U01 initiator + independent authorizer |

### Audit (`/api/v1/audit`)

| Method & path | Purpose | Authz |
|---------------|---------|-------|
| GET /audit/events | Query events (filters: entity, actor, action, date range) | U01 full; U02 summary view |

### Reports (`/api/v1/reports`)

| Method & path | Purpose | Authz |
|---------------|---------|-------|
| GET /reports/matrices/{vid}/summary | Exec summary | U01, U02 |
| GET /reports/matrices/{vid}/accountability | A/R coverage | U01, U02 |

### Preferences (`/api/v1/me/preferences`)

| Method & path | Purpose | Authz |
|---------------|---------|-------|
| GET /me/preferences | Read own prefs | any |
| PUT /me/preferences | Update own prefs | any |

## Error model

Problem details: `type`, `title`, `status`, `detail`,
`errors[]` (field-level), `request_id`. Codes:
`UNAUTHENTICATED`, `FORBIDDEN`, `NOT_FOUND`, `VALIDATION`,
`CONFLICT` (incl. concurrent-change), `LOCKED`, `QUOTA`,
`INTERNAL`.

## Concurrency

- `expected_version` on PATCH/PUT of drafts/rows → 409 `CONFLICT`
  with current version when stale (PR-20).
- Import apply uses row-level locks; conflicts produce
  reconciliation items rather than silent overwrite.

## Contract testing

OpenAPI 3.1 spec generated from FastAPI; schema snapshot tests
(contract tests, T2) in CI; breaking changes require `/api/v2/`.
