# Ownership governance, proposed workflow
Version: 0.1 | Status: future M06 design, not implemented | Approval: pending Brian

```mermaid
flowchart LR
  Propose[Propose transfer] --> Validate[Validate scope and policy]
  Validate --> Route[Create and route revision-specific request]
  Route --> Sign[Collect designated signatures]
  Sign --> Check{Quorum and owner acceptance?}
  Check -->|No| Pending[Pending or returned]
  Pending --> Route
  Check -->|Yes| Commit[Commit new ownership revision]
  Commit --> Archive[Preserve immutable history and audit]
  Route --> Fallback[Independent admin reassignment, controlled exception]
  Fallback --> Archive
```

Do not implement this diagram as authorization to build M06. Exact transition matrix and independent approver roster remain open.

As-built status (Cycle 4): foundation ENTITIES only —
`approval_policies`, `ownership_transfers`, `approval_requests`,
`signatures` (composite FK + INSERT-only), `admin_reassignments`
in migration 0002 (`backend/alembic/versions/0002_ownership_
foundation.py`, models in `backend/app/models/tables.py`).
Known carried items: `routed_by`/`routed_at` frozen at INSERT
(DECISION_LOG M02-IMPL-3); status-transition validity matrix and
supersession semantics deferred to M06.
