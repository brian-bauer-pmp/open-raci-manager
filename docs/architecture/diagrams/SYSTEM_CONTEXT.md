# System context diagram
Version: 0.1 | Status: proposed | Owner: Devin | Approval: pending Brian

```mermaid
flowchart LR
  Admin[Administrator U01] --> UI[Open RACI Manager frontend]
  Executive[Executive U02] --> UI
  Reader[Reader U03] --> UI
  Contributor[Contributor U04] --> UI
  UI --> API[Versioned API]
  API --> DB[(PostgreSQL)]
  API --> Audit[Append-only audit records]
  API --> Import[Future XLSX/ODS import M03]
  Import --> Review[Human-confirmed reconciliation M05]
```

Conceptual only; import and reconciliation are future milestone boundaries, not implemented claims.

As-built (Cycle 4): `API` = `backend/app/api/` (19 OpenAPI paths,
problem+json); `DB` = PostgreSQL 16 via SQLAlchemy/Alembic
(migrations 0001–0004); `Audit` = `audit_events` (INSERT-only,
trigger-enforced); personas U01–U04 enforced server-side from
DB-loaded Principal (`app/auth/principal.py`).
