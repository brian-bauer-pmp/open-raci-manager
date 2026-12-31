# Data relationships, conceptual
Version: 0.1 | Status: proposed | Approval: pending Brian

```mermaid
erDiagram
  USERS ||--o{ USER_ROLES : receives
  USERS ||--o{ SIGNATORY_GRANTS : receives
  MATRICES ||--o{ RACI_VERSIONS : publishes
  OWNERSHIP_TRANSFERS ||--o{ APPROVAL_REQUESTS : revises
  APPROVAL_REQUESTS ||--o{ SIGNATURES : binds
  USERS ||--o{ SIGNATURES : signs
  APPROVAL_POLICIES ||--o{ OWNERSHIP_TRANSFERS : governs
```

Conceptual names and relationships only; inspect migrations
0001–0004 (`backend/alembic/versions/`) and
`backend/app/models/tables.py` for exact keys, cardinality and
constraints.

As-built notes (verified Cycle 4, DEVIN-015):
- `APPROVAL_POLICIES ||--o{ OWNERSHIP_TRANSFERS : governs` is
  RESOLUTION-TIME, not a foreign key — `ownership_transfers` has
  no `approval_policy_id` column; the most-specific policy is
  resolved by the (future) service layer. Entities:
  `ApprovalPolicy`, `OwnershipTransfer` in tables.py.
- `USERS ||--o{ SIGNATURES : signs` maps to
  `signatures.signatory_user_id -> users.id`.
- Signature request/revision composite FK
  `(approval_request_id, revision) -> approval_requests(id,
  revision)` and INSERT-only immutability are DB-enforced
  (migration 0002 + triggers) — see `test_ownership_db.py`.
- `user_roles` gained multi-scope grants in migration 0004
  (surrogate `id` PK + UNIQUE NULLS NOT DISTINCT).
