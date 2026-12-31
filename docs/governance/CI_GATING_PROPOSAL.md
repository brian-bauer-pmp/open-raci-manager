# CI GATING PROPOSAL — pytest required-check promotion
Version: 0.2 | Status: APPROVED — Brian DEVIN-019 WP1 directed promotion; application blocked by token scope (404); Brian-facing steps below; effective state verified UNCHANGED |
Owner: Brian Bauer | Author: Devin (DEVIN-018 work package A) |
Date: 2026-12-31 | Linked: R-18, G9, TESTING_ARCHITECTURE.md

## Audit findings (evidence, not claims)

| Property | Verified state |
|---|---|
| Workflow | `.github/workflows/backend-tests.yml` — job `pytest`, runs on every PR + push to main |
| Consecutive green runs | **12/12** — entire workflow history green (runs 52901433385 → 53003069355, 2026-12-31T04:26Z → 16:51Z) |
| Runtime | ~30–57s observed (well under `timeout-minutes: 15`) |
| Determinism | postgres:16-alpine service; alembic `upgrade head` each run; tests use disposable-DB triple guard (`RUN_DB_TESTS=1` + `RACI_DISPOSABLE_TEST_DB=1` + local/dev-DB-name check); barrier-synchronized concurrency tests, zero sleeps |
| Permissions | `contents: read` only; no secrets; dev-only throwaway credentials identical to docker-compose |
| Least privilege | migrations run as `raci_owner`; tests connect as `raci_app` (DML-only); `raci_app` immutability-bypass denial is test-enforced |
| Flaky-test risk | No flakes observed in 12 runs; concurrency tests are deterministic (barrier + NOWAIT lock proof); residual flake risk Low but nonzero on shared runners |
| Current protection | `main` requires only `validate`; `enforce_admins: true`; 0 required approving reviews (Brian merges manually) |

Local verification this cycle: `pytest tests -q` → **75 passed**
(11.72s) on disposable dev DB.

## Proposal (requires Brian's explicit approval — NOT applied)

Promote the `pytest` check to **required** on `main` branch
protection:

- **Exact check context:** `pytest` (job name in
  backend-tests.yml; appears as `pytest` in PR checks).
- **Timing:** G9 allows promotion no earlier than M03; this
  proposal is readiness evidence for Brian's decision — either
  approve now (early promotion justified by 12/12 green +
  deterministic suite) or defer to M03 planning per original G9.
- **Rollback:** remove `pytest` from required status checks in
  branch protection (Settings → Branches → main → require status
  checks). One-click revert; no repo changes needed. Devin will
  NOT modify branch protection — Brian applies it.
- **Reliability threshold proposal (for ratification):**
  require ≥20 consecutive green runs AND zero flakes over a
  2-week window before promotion, OR Brian may accept the
  current 12/12 + determinism evidence now. Threshold is
  PROPOSED, not adopted.
- **Guard conditions:** `validate` remains required; pytest
  failure blocks merge only after promotion; workflow keeps
  `contents: read`, no secrets, non-cancelled main runs.

## Risks

- R-18 reduces to LOW if promoted; until then MONITORING
  (red pytest runs do not block merge — reviewers must check).
- Runner outage could block merges once required — mitigated by
  `validate` remaining the fast gate and GitHub status incident
  visibility (R-09 precedent).

## Brian-facing application steps (v0.2 — gh token lacks scope)

Devin's `gh api -X PUT .../required_status_checks` returned
**404 Not Found** — the Devin token cannot modify branch
protection. Brian (repo admin) applies this manually:

**Option 1 — GitHub UI:**
Settings → Branches → `main` branch protection rule →
"Require status checks to pass before merging" → add check
**`pytest`** alongside existing **`validate`** → Save.

**Option 2 — CLI (Brian's own auth):**
```bash
gh api -X PUT repos/brian-bauer-pmp/open-raci-manager/branches/main/protection/required_status_checks \
  -H "Accept: application/vnd.github+json" \
  --input - <<'JSON'
{"strict": false, "checks": [{"context": "validate"}, {"context": "pytest"}]}
JSON
```

**Verify effective state:**
```bash
gh api repos/brian-bauer-pmp/open-raci-manager/branches/main/protection \
  --jq '.required_status_checks.contexts'   # expect ["validate","pytest"]
```

**Rollback:** same PUT with only `[{"context":"validate"}]`,
or remove `pytest` in the UI. `validate` must always remain.

**Effective state recorded 2026-12-31 (DEVIN-019):**
`contexts=["validate"]`, `strict=false`, `enforce_admins=true`
— promotion APPROVED but NOT YET EFFECTIVE until Brian applies.
