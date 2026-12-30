# TEST EVIDENCE — Open RACI Manager

> Append one section per executed test run. Never record a test
> as passed unless it was actually executed. Include exact
> commands and results.

## Template

```
### <Test run ID> — <PR or branch>
- Date:
- Executor:
- Environment:
- Commands run:
- Result: PASS / FAIL / NOT EXECUTED
- Evidence (output excerpts, logs, screenshots):
- Notes:
```

## Log

### DOC-CHK-001 — DEVIN-001 governance setup
- Date: 2026-12-30
- Executor: Devin
- Environment: Windows, local clone of `setup/initial-governance`
- Commands run: `python scripts/validate_repo.py` (local, Windows)
- Result: PASS — "VALIDATION PASSED: structure, links, and
  governance checks OK"
- CI: GitHub Actions run 52837863305 (`validate` job) triggered on
  PR #8; queued at time of report — result pending, not claimed.
- Evidence: local output above; CI run
  https://github.com/brian-bauer-pmp/open-raci-manager/actions/runs/52837863305
- Notes: results recorded in PR "DEVIN-001: Initialize Open RACI
  Manager Governance"
