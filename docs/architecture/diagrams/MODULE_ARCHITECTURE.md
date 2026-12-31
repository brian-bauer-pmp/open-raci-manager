# Modular architecture
Version: 0.1 | Status: proposed | Approval: pending Brian

```mermaid
flowchart TB
  UI[Frontend design system / future GUI] --> API[API contracts and problem+json]
  API --> Auth[Authentication and scoped authorization]
  API --> Matrix[Matrix draft and publish service]
  API --> Admin[User, role and signatory-grant administration]
  API -. future .-> Transfer[Ownership transfer workflow M06]
  Matrix --> DB[(PostgreSQL constraints and immutable versions)]
  Admin --> DB
  Auth --> DB
  Transfer -. future .-> DB
  DB --> Evidence[Audit and test evidence]
```

Dotted arrows mark deferred functionality (M03 import, M05
reconciliation, M06 transfer workflow — entities exist since
migration 0002 but no workflow endpoints).

As-built mapping (verified Cycle 4, DEVIN-015):
- `API` → `backend/app/api/routes_{health,raci,admin,me}.py`
- `Auth` → `backend/app/auth/` (principal.py, permissions.py,
  scope.py, identity.py)
- `Matrix` → `backend/app/services/publish.py` +
  `routes_raci.py` draft endpoints
- `Admin` → `routes_admin.py` (users/roles/signatory grants,
  denial auditing)
- `DB` → `backend/app/models/tables.py` +
  `backend/alembic/versions/0001–0004`
- `Evidence` → `audit_events` table + `docs/testing/`
