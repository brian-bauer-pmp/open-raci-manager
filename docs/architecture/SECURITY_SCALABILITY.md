# SECURITY & SCALABILITY PLAN — M02 (PROPOSED)

> **STATUS: PROPOSED — Q6/Q7/Q8 directionally approved by Brian
> (DEVIN-009); numeric targets remain PROVISIONAL pending approval.**

## Performance targets (PROVISIONAL — Q6/D-series: measurable MVP
targets approved as direction; **every number below requires
Brian's explicit approve/amend — NONE are approved**)

| # | Scenario | Proposed target | Workload assumption | Measurement method | Rationale |
|---|----------|-----------------|--------------------|--------------------|-----------|
| P1 | Read published matrix | p95 < 500 ms | ≤5k activities, single matrix, warm cache | k6/locust GET loop, p95 over 10k reqs | Interactive UX floor |
| P2 | Draft save (row edit) | p95 < 300 ms | single-row PATCH, optimistic concurrency | same, mutation mix | Editing responsiveness |
| P3 | Publish version | < 5 s | ≤5k activities → snapshot + version rows | timed publish endpoint, 100 iterations | Publish is rare; batch OK |
| P4 | Import 10k-row XLSX/ODS | async job < 10 min | 10k rows, avg 8 cols, validation on | job-duration metric, synthetic fixture | Async UX acceptable |
| P5 | Match proposals (10k rows) | async < 15 min | deterministic matcher + LLM-free path | job-duration metric | Heavier compute, still async |
| P6 | Audit query (filtered) | p95 < 1 s | 1-year window, indexed filters | k6 query suite | Compliance lookups |
| P7 | Concurrent users | 100 sustained | mixed read:write 4:1 | k6 VU ramp to 100, 30 min soak | MVP scale assumption |

**Data-volume assumptions:** ≤50 matrices/project, ≤10k
rows/matrix, ≤1M audit events/year initial; 10× headroom.

**Brian action required per row:** approve as-is / amend value /
defer. RPO/RTO: proposed RPO ≤ 15 min (WAL archiving + nightly
backup), RTO ≤ 4 h — also unapproved. Measurement harness:
k6 or locust, synthetic fixtures only, run in M07 perf suite
(TESTING_ARCHITECTURE.md).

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
- **Encryption at rest:** REQUIRED (D4) — database volumes,
  uploaded original files (object-storage SSE), and backups all
  encrypted at rest.
- **Managed keys, provider-neutral (D4):** a `KeyManagement`
  interface (encrypt/decrypt/wrap/unwrap/rotate) with pluggable
  backends — cloud KMS, Vault, or OpenBao — so no vendor is
  hard-coded; product selection remains open. Key lifecycle
  (rotation schedule, escrow, destruction) in deployment
  runbook; backup encryption verified in restore tests.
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
