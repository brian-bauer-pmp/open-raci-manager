# SECURITY & SCALABILITY PLAN — M02 (PROPOSED)

> **STATUS: PROPOSED — pending Brian's approval.**

## Performance targets (proposed — need Brian confirmation, issue #5)

| Scenario | Target |
|----------|--------|
| Read published matrix | p95 < 500 ms |
| Draft save (row edit) | p95 < 300 ms |
| Publish version (≤5k activities) | < 5 s |
| Import 10k-row XLSX/ODS | async job, progress visible, < 10 min |
| Match proposals (10k rows) | async, < 15 min |
| Audit query (filtered) | p95 < 1 s |
| Concurrent users | 100 sustained |

## Data-volume assumptions

- ≤ 50 matrices/project, ≤ 10k rows/matrix, ≤ 1M audit events/year
  initial; growth 10× headroom.

## Database strategy

- PostgreSQL 16+; connection pooling (pgbouncer or SQLAlchemy
  pool); read replicas deferred until needed.
- Indexes per DATA_MODEL_M02.md; partition `audit_events` by
  month when volume justifies (deferred decision).
- Backups: nightly pg_dump + WAL archiving; PITR target ≤ 15 min
  RPO (proposed); quarterly restore test.

## Concurrency strategy

- Optimistic concurrency (`expected_version`) on drafts/rows.
- Import apply: row-level `FOR UPDATE` + conflict →
  reconciliation item (never silent overwrite) — PR-20.
- Job queue (Redis/RQ or Postgres-backed) for import/matching —
  keeps API stateless (SCALABILITY.md).

## Threat-modeling scope (M02–M04)

- STRIDE per module; priority: authz bypass, signatory spoofing,
  spreadsheet parser attacks (formula injection, zip bombs,
  entity expansion), audit tampering, session hijack, IDOR on
  matrix/version IDs.
- P07 Security Architect + V03 Security Auditor review gates.

## Encryption & secrets

- TLS in transit (required); encryption at rest via provider/
  disk-level (app-level TBD — open decision).
- Secrets: environment/secret manager only; never in repo;
  `.env.example` with placeholders only.
- Original files in object storage with sha256 integrity.

## Logging & monitoring

- Structured JSON logs; request_id correlation; audit_events is
  the authoritative trail (logs are operational, not compliance).
- Metrics: API latency, job queue depth, authz denial rate,
  import failure rate. Alerting thresholds TBD.

## Deployment assumptions (proposed)

- Docker Compose for dev; single VPS/container platform or managed
  PaaS for MVP; avoid Kubernetes until scale demands.
- Frontend static build served by FastAPI or CDN.

## Assumptions requiring Brian's approval

1. Performance targets above (issue #5).
2. Deployment platform preference (VPS vs PaaS).
3. Encryption-at-rest requirement level.
4. Backup/RPO targets.
5. Whether local-accounts auth fallback is permitted for MVP.
