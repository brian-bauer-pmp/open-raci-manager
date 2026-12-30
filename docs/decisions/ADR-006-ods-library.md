# ADR-006: ODS Library Selection (ezodf vs odfpy)

- **Date:** 2026-12-30 (revised DEVIN-006 — licensing corrected)
- **Status:** **APPROVED DIRECTION — odfpy preferred candidate,
  Apache-2.0 licensing option**; final dependency acceptance
  remains conditional on compatibility and round-trip testing
  (M03). No library installed or integrated during M01.
- **Milestone:** M02 (informs M03)
- **Related:** ADR-005, issues #4, #16 (M02-08), PR-04/PR-17
- **Type:** Supporting ADR for ADR-005 spreadsheet stack

## Context

Requirements mandate XLSX **and ODS import/export** (PR-04/PR-17)
with downloadable standardized templates (PR-18). XLSX is covered
by `openpyxl` (MIT, actively maintained). ODS needs a Python library.
Candidates evaluated: `ezodf` and `odfpy` (plus `odfdo` noted as
alternative).

## Licensing evidence (verified upstream 2026-12-30)

### odfpy — dual-licensed

- **Authoritative source:** upstream README
  (github.com/eea/odfpy, master branch, "REDISTRIBUTION LICENSE"
  section): *"It is distributed under both GNU General Public
  License v.2 or (at your option) any later version or APACHE
  License v.2."*
- License files present in repo: `GPL-LICENSE-2.txt` and
  `APACHE-LICENSE-2.0.txt`.
- **Correction from DEVIN-005:** odfpy is NOT GPL-only; recipients
  may elect **Apache License 2.0**, which is permissive and
  compatible with open-source distribution.
- **Compliance requirement:** when using Apache-2.0, retain
  copyright notices and license text; include NOTICE attribution if
  distributing. Apache-2.0 elected option must be documented in
  the dependency inventory.

### ezodf — MIT (with one caveat)

- **Authoritative source:** `LICENSE.txt` in
  github.com/T0ha/ezodf — standard MIT license text
  (Copyright 2012 Manfred Moitzi).
- **Caveat / remaining uncertainty:** upstream issue #34 reports
  GPL-3.0 license text embedded in `__init__.py`. Not independently
  verified in this review; flagged for follow-up before any ezodf
  use. PyPI metadata declares MIT.
- **Correction from DEVIN-005:** licensing is MIT per upstream
  LICENSE.txt; it is no longer described as "ambiguous" — the
  __init__.py discrepancy is recorded as residual uncertainty.

## Evaluation (corrected)

| Criterion | ezodf 0.3.2 | odfpy 1.4.1 |
|-----------|-------------|-------------|
| ODS import | Yes (read/parse) | Yes (mature, complete ODF 1.2 read) |
| ODS export | Yes (create/write) | Yes (create/write, grammar-validated) |
| Python compatibility | Py3.2+ nominally; SyntaxWarning on 3.13 (issue #40, Oct 2025); last release targets older Python | Pure Python, broad compat; used by pandas at scale |
| Maintenance | **Inactive** — last release Dec 2015; no commits ~9 yrs; 15 open issues incl. broken mime detection (#35) | **Low but alive** — repo pushed Nov 2026; v1.4.1 (2020); community calls it "practically dead" (issue #123) but PRs merged 2025–2026; ODF 1.3 unsupported (#138) |
| Security | No known CVEs; unmaintained = unpatched risk | No known CVEs; same unmaintained-code risk; grammar validation reduces malformed-output risk |
| Licensing | MIT (LICENSE.txt); caveat: GPL text reported in `__init__.py` (issue #34, unverified) | **Dual: GPL-2.0+ OR Apache-2.0** — Apache-2.0 elected |
| Dependency complexity | Single package, minimal deps | Single package, minimal deps |
| Round-trip feasibility | Possible but unmaintained — risky for template fidelity | Feasible; pandas proves real-world ODS round-trips; needs dedicated tests |
| Template suitability | Usable | Better — grammar validation prevents invalid ODS output |
| Ecosystem proof | ~278k monthly downloads | ~6.5M monthly downloads (pandas dependency) |

## Recommendation (approved direction)

**Use `odfpy` for ODS import/export under the Apache License 2.0
election**, subject to:

- Compatibility and round-trip testing in M03 (mandatory).
- Dependency inventory records Apache-2.0 election + notices.
- ezodf rejected: unmaintained since 2015 (last release 0.3.2),
  broken mime detection (issue #35), Python 3.13 warnings — the
  license is MIT, but maintenance risk is disqualifying.

## Remaining uncertainties

- odfpy maintenance is minimal; ODF 1.3 unsupported (targets 1.2) —
  acceptable if target users run LibreOffice/Excel-compatible tools;
  verify in M03 UAT.
- ezodf `__init__.py` GPL-text discrepancy (issue #34) — moot unless
  ezodf is reconsidered.
- If odfpy fails round-trip testing, fallback: evaluate `odfdo`
  (github.com/jdum/odfdo) or template-XML generation.

## Compliance requirements for distribution

- Elect and record Apache-2.0 for odfpy; retain license texts.
- `openpyxl` is MIT — no copyleft concerns.
- All dependencies must be listed with license in the project
  dependency inventory (P11 Open-Source Maintainer reviews at M02).

## Decision status

- **Approved direction (per DEVIN-006 authorization):** odfpy is
  the preferred ODS library candidate under Apache-2.0.
- **Still conditional:** final acceptance requires M03
  compatibility + round-trip test evidence.
