# API CONTRACT SPECIFICATION — M02 (PROPOSED)

> **STATUS: DEFERRED — M03 gate for import contracts (issue
> #16); reconciliation interfaces deferred to M05 (issue #17),
> per Brian's DEVIN-022 ratification.** Versioned per
> API_STANDARDS.md (`/api/v1/`). No endpoints implemented —
> correct for M02 scope.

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

## Implementation status (DEVIN-015 / Cycle 4)

Implemented and verified (`backend/app/api/`, tests in
`backend/tests/`):

| Contract endpoint | Implementation | Status |
|-------------------|----------------|--------|
| GET /health, /ready | routes_health | Implemented (liveness/readiness) |
| GET /matrices | `GET /api/v1/matrices` + `limit`/`offset` pagination, scope-filtered | Implemented; pagination added C2 |
| POST /matrices | `POST /api/v1/matrices` (U01) | Implemented |
| GET /matrices/{id} | `GET /api/v1/matrices/{id}` (scope-checked, 404 no-leak) | Implemented |
| Rows/assignments | `POST /matrices/{id}/rows`, `PUT /rows/{rid}/assignments` | Implemented (draft-layer; contract's `/drafts/*` abstraction maps to live rows — see deviation) |
| Publish | `POST /api/v1/matrices/{id}/publish` `{expected_version}` | Implemented (atomic, 409 stale) |
| GET versions | `GET /matrices/{id}/versions`, `GET /versions/{vid}` | Implemented |
| GET /audit/events | `GET /api/v1/audit/events` — U01 full, U02 summary (no actor id), filters + pagination | Implemented C2 |
| GET /users, POST /users, GET/PATCH /users/{id} | `GET/POST /api/v1/users`, `GET/PATCH /api/v1/users/{id}` — global U01 only, paginated, audited | Implemented C3 |
| POST /users/{id}/roles | `POST /api/v1/users/{id}/roles` — scoped U01 coverage required; no self-escalation beyond grantor coverage | Implemented C3 |
| GET/POST /signatory-grants, POST .../revoke, .../renew | `GET/POST /api/v1/signatory-grants`, `POST /api/v1/signatory-grants/{id}/revoke|renew` — scoped U01, self-grant/self-renewal denied, 90-day cap, >90d extensions fail CLOSED (approver roster OPEN) | Implemented C3 |
| GET /me | `GET /api/v1/me` — principal identity, roles, signatory grants, preferences | Implemented C4 |
| GET/PUT /me/preferences | `GET/PUT /api/v1/me/preferences` — own prefs only, partial upsert, `font_size` CHECK-validated, audited | Implemented C4 |
| PATCH /matrices/{id} | `PATCH /api/v1/matrices/{id}` — draft-only name edit | Implemented C4 |

**Cycle-3 additions:** all mutations emit `audit_events`
(`user.create`, `user.update`, `user_role.grant`,
`signatory_grant.create|revoke|renew`) with before/after refs.
Errors use `ApiError` → `application/problem+json` (`Request failed`
title; publish errors keep `Publish failed`).

**Cycle-4 additions (DEVIN-015):**
- `user_roles` multi-scope grants (migration `0004`): surrogate
  `id` PK + `UNIQUE NULLS NOT DISTINCT (user_id, role_code,
  scope_type, scope_id)` + `ck_user_role_scope_pair` — same role
  allowed at distinct scopes; exact duplicates (incl. global)
  still 409. Cycle-3 single-scope limitation removed.
- **Denial auditing:** authorization/policy denials on admin
  endpoints (`user.*`, `user_role.grant`, `signatory_grant.*`)
  write `<action>.denied` audit events (committed before the
  error is raised; actor_role records the real caller).
- **U04 draft-edit (T4):** `POST /matrices`, row create,
  assignment PUT and `PATCH /matrices/{id}` now allow U04 holding
  a scope grant covering the target — U04 must have created the
  matrix (`created_by`) and it must be `status='draft'`; publish
  remains U01-only (NA-02). Non-covered/invisible matrices →
  404 no-leak; visible-but-not-editable → 403.
- `scripts/generate_ts_types.py` generates
  `frontend/src/api/openapi-types.ts` from the OpenAPI snapshot —
  regenerate in the same commit as any intentional API change.

**OpenAPI contract test (T5):** `backend/tests/openapi.snapshot.json`
is a deterministic (sort_keys) snapshot of `app.openapi()`;
`test_openapi_contract.py` fails on ANY schema drift. Change
control: intentional schema changes regenerate the snapshot in the
same commit and are called out in the PR; breaking changes require
`/api/v2/` per this document.

**`/drafts` contract decision (T4 — APPROVED by Brian 2026-12-31, DEVIN-015 final approval / CTRL-005):**
- Contract models drafts as first-class `/drafts/{did}` resources;
  implementation uses the matrix's live rows as the working draft
  (per DATA_MODEL_M02). Publish path is
  `/matrices/{id}/publish`, not `/drafts/{did}/publish`.
- **Approved decision (DEVIN-014 recommendation, ratified DEVIN-015):** retain the matrix-scoped live
  draft for M02 — it already provides identity (matrix id),
  optimistic concurrency (`lock_version`/`expected_version`),
  atomic publish and immutable versions, and matches
  DATA_MODEL_M02. Defer first-class `/drafts/{did}` resources to
  M04 planning, when UI workflow requirements (multiple concurrent
  drafts, draft templates, transfer-scoped drafts) are known.
  Non-breaking alignment only: no contract change made; if Brian
  approves first-class drafts later, `/drafts` can be added as a
  new resource without breaking existing paths.
- `POST /matrices` contract allows U04 draft creation — **implemented
  C4** (own-draft, scope-covered, draft-status only; see Cycle-4
  additions above).
- Auth (`/auth/*` — login/logout/session), transfers,
  imports/exports, reconciliation, reports: **not yet implemented**
  (later cycles; entities exist for transfers since migration
  0002). `/me` + `/me/preferences` implemented C4.

**Error model:** all errors return `application/problem+json`
with `type/title/status/detail/request_id`; `X-Request-Id` header
correlates. Validation errors → 422 problem+json (verified).
Status codes verified: 401 unauthenticated, 403 forbidden,
404 not-found/no-leak, 409 conflict (stale version, duplicate A,
duplicate seq), 422 validation/publish-rule.

**Idempotency:** `PUT /rows/{rid}/assignments` is naturally
idempotent (upsert on (row,person)). Publish is intentionally
non-idempotent — each call creates a new version guarded by
`expected_version`; retries with the same expected_version after
success correctly return 409 (client must refetch).
