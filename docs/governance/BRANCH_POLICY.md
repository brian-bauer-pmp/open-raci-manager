# BRANCH POLICY — Open RACI Manager

## Protected branch

- `main` is the only protected branch. It always reflects approved,
  merged work and is never edited directly.

## Branch naming

Development branches must follow:

```
<type>/<short-description>
```

Approved types:

| Type | Purpose |
|------|---------|
| `setup/` | Repository and governance setup |
| `feat/` | New functionality |
| `fix/` | Bug fixes |
| `docs/` | Documentation-only changes |
| `test/` | Test-only changes |
| `refactor/` | Code restructuring without behavior change |
| `chore/` | Maintenance, dependency updates |

Examples: `feat/raci-import`, `fix/audit-export`, `docs/user-guide`.

## Rules

1. All work happens on a development branch.
2. Changes reach `main` only via pull request.
3. Pull requests require Brian Bauer's approval before merge.
4. Devin must never merge a pull request.
5. Force pushes and branch deletion on `main` are prohibited.
6. Branch protection settings are defined in
   `project/DECISION_LOG.md` (ADR-001) and verified in
   `.github/workflows/` checks.
7. If branch protection cannot be enforced (e.g., plan
   limitations), the limitation must be reported to Brian
   with manual configuration steps.

## Pull request requirements

Every PR must state:

- Requirements covered (linked to `docs/requirements/`).
- Test categories executed and actual results.
- Manual testing instructions where applicable.
- Risks, open issues, and decisions requiring approval.
