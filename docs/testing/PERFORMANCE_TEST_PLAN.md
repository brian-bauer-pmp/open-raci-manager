# PERFORMANCE TEST PLAN — Open RACI Manager

> **STATUS: DRAFT** — targets pending Brian's approval.

## Scope

Performance testing applies once the application exists (M04+).
Initial targets are placeholders to be confirmed.

## Draft targets

| Scenario | Draft target |
|----------|--------------|
| Read published matrix | p95 < 500 ms |
| Publish version | completes < 5 s for matrices ≤ 5k activities |
| Spreadsheet import (10k rows) | completes asynchronously; progress visible |
| Match suggestion generation | asynchronous; results within agreed window |
| Audit query (filtered) | p95 < 1 s |

## Approach

- Load tests against staging with synthetic data only.
- Record baseline before optimization work.
- Matching/import workloads run async per `SCALABILITY.md`.
- Results appended to `TEST_EVIDENCE.md`.

## Entry criteria

- M04 RACI GUI complete enough to exercise core flows.
- Synthetic dataset defined (no real data).
