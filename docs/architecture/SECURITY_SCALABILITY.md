# SECURITY & SCALABILITY PLAN — M02 (PROPOSED)

> **STATUS: PROPOSED — Q6/Q7/Q8 directionally approved by Brian
> (DEVIN-009); numeric targets remain PROVISIONAL pending approval.**

## Performance targets (PROVISIONAL — Q6: measurable MVP targets
approved as a direction; the numbers below still require Brian's
separate approval before they become acceptance criteria)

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

## Encryption & secrets (DECIDED — Q8, DEVIN-009)

- **Encryption in transit:** TLS required everywhere (already).
- **Encryption at rest:** REQUIRED — database volumes, uploaded
  original files (object storage SSE-KMS or equivalent), and
  backups must all be encrypted at rest.
- **Managed keys/secrets:** cloud KMS or equivalent managed key
  service; secrets via env/secret manager only; never in repo;
  `.env.example` placeholders only. Key lifecycle (rotation,
  escrow, destruction) documented in deployment runbook; backup
  encryption verified in restore tests.
- Original files in object storage with sha256 integrity.

## Logging & monitoring

- Structured JSON logs; request_id correlation; audit_events is
  the authoritative trail (logs are operational, not compliance).
- Metrics: API latency, job queue depth, authz denial rate,
  import failure rate. Alerting thresholds TBD.

## Deployment assumptions (DECIDED direction — Q7, DEVIN-009)

- **Local development:** Docker Compose — confirmed.
- **Design:** deployment-neutral — no platform-specific services
  required; 12-factor config; Postgres + object-storage + queue
  interfaces abstracted behind adapters.
- **Production platform: OPEN** — deferred to M07; candidates
  (VPS/container PaaS) documented but not chosen.
- Frontend static build served by FastAPI or CDN.

## Assumptions still requiring Brian's approval

1. **Numeric performance targets** in the table above (Q6
   direction approved; values provisional — issue #5).
2. Backup/RPO/RTO numbers (proposed RPO ≤ 15 min; needs approval).
3. Production deployment platform (Q7 — deferred to M07).
4. Key-management product selection (Q8 direction approved;
   specific KMS choice open).
5. ~~Local-accounts fallback~~ — DECIDED (Q1): dev-only,
   refused in deployed envs.
