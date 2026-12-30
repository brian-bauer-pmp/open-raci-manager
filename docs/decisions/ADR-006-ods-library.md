# ADR-006: ODS Library Selection (ezodf vs odfpy)

- **Date:** 2026-12-30
- **Status:** **PROPOSED — pending Brian Bauer's approval**
- **Milestone:** M02 (informs M03)
- **Related:** ADR-005, issues #4, #16 (M02-08), PR-04/PR-17
- **Type:** Supporting ADR for ADR-005 spreadsheet stack

## Context

Requirements mandate XLSX **and ODS import/export** (PR-04/PR-17)
with downloadable standardized templates (PR-18). XLSX is covered
by `openpyxl` (MIT, actively maintained). ODS needs a Python library.
Candidates evaluated: `ezodf` and `odfpy` (plus `odfdo` noted as
alternative).

## Evaluation

| Criterion | ezodf 0.3.2 | odfpy 1.4.1 |
|-----------|-------------|-------------|
| ODS import | Yes (read/parse) | Yes (mature, complete ODF 1.2 read) |
| ODS export | Yes (create/write) | Yes (create/write, grammar-validated) |
| Python compatibility | Py3.2+ nominally; SyntaxWarning on 3.13 (issue #40, Oct 2025); last release targets older Python | Pure Python, broad compat; used by pandas at scale |
| Maintenance | **Inactive** — last release Dec 2015; no commits ~9 yrs; 15 open issues incl. broken mime detection (#35) | **Low but alive** — repo pushed Nov 2026; v1.4.1 (2020); community calls it "practically dead" (issue #123) but PRs merged 2025–2026; ODF 1.3 unsupported (#138) |
| Security | No known CVEs; unmaintained = unpatched risk | No known CVEs; same unmaintained-code risk; grammar validation reduces malformed-output risk |
| Licensing | **Ambiguous** — PyPI says MIT; repo contains GPL-3.0 text (`__init__.py`, issue #34); dual-license unclear | **GPL-2.0** — copyleft; fine for internal tool, requires review for open-source distribution model |
| Dependency complexity | Single package, minimal deps | Single package, minimal deps |
| Round-trip feasibility | Possible but unmaintained — risky for template fidelity | Feasible; pandas proves real-world ODS round-trips; needs dedicated tests |
| Template suitability | Usable | Better — grammar validation prevents invalid ODS output |
| Ecosystem proof | ~278k monthly downloads | ~6.5M monthly downloads (pandas dependency) |

## Evidence

- ezodf: pypi.org/project/ezodf (v0.3.2, 2015); github.com/T0ha/ezodf
  issues #34 (GPL text), #35 (broken mime), #37 (orphaned status),
  #40 (Python 3.13 SyntaxWarning).
- odfpy: pypi.org/project/odfpy (v1.4.1); github.com/eea/odfpy —
  license `gpl-2.0`, pushed_at 2026-11-04, issues #123 (status),
  #138 (ODF 1.3 gap).
- Alternative noted by community: `odfdo` (github.com/jdum/odfdo)
  — more active; not fully evaluated here.

## Recommendation (proposed)

**Use `odfpy` for ODS import/export**, subject to Brian's
licensing ruling:

- It is the de facto standard (pandas ships it), has the largest
  real-world ODS test surface, supports both read and write, and
  validates output against the ODF grammar — important for
  standardized templates (PR-18).
- ezodf is effectively abandoned (last release 2015) and carries a
  license ambiguity (MIT vs GPL-3.0) — rejected.

**Licensing caveat for Brian:** odfpy is GPL-2.0. Using it as a
server-side library in a separate application is generally
acceptable, but if Open RACI Manager distributes derivative code
or links statically, GPL obligations may apply. Alternatives if
GPL is unacceptable: `odfdo` (evaluate in M03) or ODS export via
controlled template XML generation.

## Risks

- ODF 1.3 unsupported (odfpy targets 1.2) — LibreOffice reads 1.2
  fine; verify target users' tools.
- Both candidates are low-activity; pin versions and add
  round-trip tests (T2) early in M03.
- If Brian rejects GPL-2.0, fallback evaluation of `odfdo` required
  before M03 build.

## Decision required from Brian

1. Approve odfpy (accept GPL-2.0 dependency) or require a
   permissive alternative (`odfdo` evaluation).
2. Confirm ODS export is required for MVP (PR-17 says import+export;
   if export deferred, import-only could use pandas/odfpy read path).
