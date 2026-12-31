# M03 TEST MATRIX — Requirements → Tests → Fixtures
Version: 0.1 | Status: **PLANNED — nothing EXECUTED for M03** |
Owner: Brian Bauer | Author: Devin | Date: 2026-12-31
Baseline: `main` @ da48b2b. Scope: DEVIN-024 WP3.
Every row is **PLANNED** unless marked EXECUTED. Planned tests
have NOT passed — they define the acceptance gate for M03
implementation. Existing-suite evidence (75 backend tests,
validators, CI) is EXECUTED and listed separately at bottom.

Categories: **D1** positive/happy-path · **D2** negative/
security · **D3** regression/governance.

## Template & format tests

| Test ID | Req | Category | Fixture | Expected | Automation | Status |
|---|---|---|---|---|---|---|
| TPL-01 | REQ-01 | D1 | template spec | XLSX template downloads, headers exact | pytest + openpyxl read-back | PLANNED |
| TPL-02 | REQ-01 | D1 | example file | example imports 100% clean | pytest pipeline | PLANNED |
| TPL-03 | REQ-01 | D2 | renamed header | fatal IMP-COL error, zero rows | pytest | PLANNED |
| TPL-04..06 | REQ-02 | D1/D2 | same for ODS via odfpy | same expectations | pytest | PLANNED |
| FIX-01 | REQ-04 | D3 | fixture corpus | corpus loads; drift detected in CI | pytest fixture lint | PLANNED |
| DOC-01 | REQ-03 | D3 | SPREADSHEET_SPEC.md | boundaries match parser behavior | doc review + contract test | PLANNED |

## Mapping, validation & job tests

| Test ID | Req | Category | Fixture | Expected | Automation | Status |
|---|---|---|---|---|---|---|
| MAP-01..04 | REQ-05 | D1/D2 | mapping spec + bad maps | required-column enforcement; actionable errors | pytest | PLANNED |
| VAL-01..08 | REQ-06 | D1/D2 | bad role enum, dup row, bad type, missing person | row-level errors w/ line+field+suggestion | pytest | PLANNED |
| VAL-09..12 | REQ-07 | D2 | ambiguous person, dup activity | match queue entry; NEVER auto-accept | pytest + assertion no auto-accept | PLANNED |
| NEG-01..05 | REQ-08 | D2 | fatal mid-parse, oversized, corrupt | job FAILED; zero staged/RACI rows persisted | pytest DB-count assertions | PLANNED |
| JOB-01..05 | REQ-09 | D1/D2 | lifecycle transitions, cancel, timeout | legal transitions only; safe terminal states | pytest | PLANNED |
| JOB-06..08 | REQ-26 | D2 | cancel mid-import, retry | no partial state; retry = new job | pytest | PLANNED |
| AUD-01..06 | REQ-10/14 | D3 | import lifecycle | audit_events per transition; uploader+ts present | pytest audit query | PLANNED |

## Matching & staging contract tests

| Test ID | Req | Category | Fixture | Expected | Automation | Status |
|---|---|---|---|---|---|---|
| MAT-01..03 | REQ-11 | D3 | ambiguous rows | MatchSuggestion records; contract frozen; no workflow | pytest contract | PLANNED |
| API-01..03 | REQ-12 | D3 | staging endpoints spec | contract documented; GUI not required | contract review | PLANNED |

## Immutability & boundary tests

| Test ID | Req | Category | Fixture | Expected | Automation | Status |
|---|---|---|---|---|---|---|
| IMM-01..04 | REQ-13 | D3 | import vs published version | published raci_versions byte-identical after import | pytest | PLANNED |
| BND-01..03 | REQ-15 | D3 | import attempting approval write | rejected; approval state untouched | pytest | PLANNED |

## Export & round-trip tests

| Test ID | Req | Category | Fixture | Expected | Automation | Status |
|---|---|---|---|---|---|---|
| EXP-01..08 | REQ-16/17 | D1 | export both formats | valid files; semantics preserved | pytest + reopen | PLANNED |
| RT-01..06 | REQ-18 | D1/D3 | golden files per format | deterministic semantic diff = empty | pytest golden diff | PLANNED |
| RT-07..09 | REQ-19 | D2 | formula/merge/metadata cases | documented loss manifest entries; no silent loss | pytest | PLANNED |

## Security & privacy tests

| Test ID | Req | Category | Fixture | Expected | Automation | Status |
|---|---|---|---|---|---|---|
| SEC-01..08 | REQ-20 | D2 | macro-laden, external-link, formula-injection, zip-bomb files | all rejected/quarantined; no execution | pytest security fixtures | PLANNED |
| SEC-09..11 | REQ-21 | D2 | oversize file, row/col bomb, slow parse | limits enforced; timeout → FAILED | pytest | PLANNED |
| SEC-12..14 | REQ-23 | D2 | path-traversal filename, weird MIME | sanitized storage; rejection | pytest | PLANNED |
| PRIV-01..04 | REQ-22 | D3 | file with personal metadata | retention per #51 (BLOCKED until decided); metadata flagged | manual + pytest | PLANNED — gated on #51 |
| AUTHZ-01..04 | REQ-24 | D2 | unauthorized role import attempt | 403 + denial audit event | pytest | PLANNED |

## UX contract & scale tests

| Test ID | Req | Category | Fixture | Expected | Automation | Status |
|---|---|---|---|---|---|---|
| UX-01..03 | REQ-25 | D1 | error payload sample | structured JSON + codes for every error class | pytest schema check | PLANNED |
| A11Y-01 | REQ-27 | D3 | contract review | M03 outputs don't preclude WCAG AA | design review | PLANNED |
| PERF-01 | REQ-28 | D1 | 10k-row valid XLSX+ODS fixtures | async job; progress events emitted; no request blocking | pytest + timing | PLANNED — thresholds D-06 OPEN |
| PERF-02 | REQ-28 | D2 | 50k-row stress fixture (candidate B-06 limit) | graceful handling; timeout → FAILED not hang | pytest + timing | PLANNED — limits PROPOSED ONLY |
| PERF-03 | REQ-28 | D2 | concurrent 3× import jobs | queueing/isolation; no cross-job state bleed | pytest | PLANNED |
| PERF-04 | REQ-29 | D1 | measure import/export duration vs provisional P-targets | numbers recorded as evidence; NO pass/fail until D-06 thresholds set | pytest + timing log | PLANNED — thresholds D-06 OPEN |

## Test data plan

- **Golden corpus:** `backend/tests/fixtures/m03/` — valid
  XLSX+ODS templates, one file per error class, Unicode
  (CJK/emoji/RTL) names, 10k-row perf file. Versioned.
- **Synthetic personal data:** marked fixtures only; no real
  personal data in repo (privacy).
- **Negative corpus:** corrupt zip, wrong MIME, macro-enabled
  .xlsm renamed, external-link .ods, 50MB file, 100k rows.

## EXECUTED evidence (existing suite — unchanged by M03)

| Check | Command | Result | Date |
|---|---|---|---|
| Backend tests | `pytest backend/tests -q` (guard armed) | 75 passed (last full run DEVIN-018; unchanged code since) | 2026-12-31 |
| Repo validation | `python scripts/validate_repo.py` | PASS | 2026-12-31 |
| Docs D2/D3 | `python scripts/validate_docs.py --category D2/D3` | PASS / PASS | 2026-12-31 |
| Persona parity | `python scripts/check_persona_matrix_parity.py` | PASS | 2026-12-31 |
| CI | `gh pr checks` | validate + pytest PASS (both required) | 2026-12-31 |

## Coverage summary

29 requirements → ~120 planned test cases across D1/D2/D3 ·
0 M03 tests executed (planning only) · gaps: none mapped;
PRIV-01..04 explicitly gated on #51; PERF thresholds gated
on D-06.

## Persona acceptance scripts (manual UAT — PLANNED, post-M04)

Simulated persona PASS never substitutes for these; they require
the M04 GUI (or API-equivalent manual steps) and real users.

| Script ID | Persona | Scenario | Steps (manual) | Pass criteria | Status |
|---|---|---|---|---|---|
| UAT-M03-01 | U01 admin | Download template, fill, import | 1. Download XLSX template 2. Enter 20 RACI rows 3. Upload 4. Review errors | Clean import to review queue; zero silent drops | PLANNED |
| UAT-M03-02 | U04 contributor | Unauthorized import attempt | Attempt import with contributor role | 403 + denial audit event; no partial state | PLANNED |
| UAT-M03-03 | U03 reader | Export published RACI | Export to XLSX + ODS, reopen in spreadsheet app | Semantics intact; loss manifest matches doc | PLANNED |
| UAT-M03-04 | X02/privacy | Inspect stored import file | Locate staged file; check metadata/retention flags | Metadata stripped/flagged; retention per #51 policy | PLANNED — gated #51 |
| UAT-M03-05 | P08/V04 | Keyboard-only error review | Navigate error report keyboard-only, screen reader | All errors reachable; codes announced | PLANNED — M04 |
| UAT-M03-06 | V02 | Round-trip fidelity check | Export→import same matrix twice; diff | Semantic diff empty; losses in manifest | PLANNED |
