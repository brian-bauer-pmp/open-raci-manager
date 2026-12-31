# SPREADSHEET FORMAT SPECIFICATION — M02 (PROPOSED)

> **STATUS: DEFERRED — M03 gate (issue #4, Brian's DEVIN-022
> ratification).** Q9 directionally approved by Brian
> (DEVIN-009): CSV exclusion confirmed; XLSX/ODS only. Spec details
> pending approval.**
> Resolves issue #4 at specification level; linked to issue #16
> (M02-08). CSV is NOT approved for MVP. No import/export code.

## Approved formats

- **XLSX** via `openpyxl` (MIT)
- **ODS** via `odfpy` under **Apache-2.0** election (ADR-006)

## Workbook structure

- Exactly one worksheet named `RACI` (additional sheets ignored
  with warning).
- Header row 1 = column names (case-insensitive, trimmed).
- Data rows 2..N. Blank rows skipped; fully-empty file rejected.

## Columns

### Required

| Column | Type | Rules |
|--------|------|-------|
| `Activity` | string, ≤200 chars | Non-empty; trimmed |
| `Role` | string | Must match existing `roles.name` or be auto-created flag `?new` |
| `Person` | string | Display name; matched to `persons` via matching module |
| `R` | `Y`/`N`/`1`/`0`/blank | Responsible flag |
| `A` | `Y`/`N`/`1`/`0`/blank | Accountable flag |
| `C` | `Y`/`N`/`1`/`0`/blank | Consulted flag |
| `I` | `Y`/`N`/`1`/`0`/blank | Informed flag |

Alternative compact form (choose ONE per file — detected by header):

| Column | Type | Rules |
|--------|------|-------|
| `Activity` | string | As above |
| `Person` | string | As above |
| `RACI` | string ∈ {R,A,C,I,N} | Single assignment per row |

### Optional

| Column | Type | Rules |
|--------|------|-------|
| `Description` | string ≤2000 | Row description |
| `PersonEmail` | email | Disambiguates person matching |
| `RoleCode` | string | Explicit role key if names collide |
| `Notes` | string ≤1000 | Free text, preserved in audit |

## Metadata fields (not columns — recorded on import_jobs)

- `uploader_id` (from session), `imported_at` (server timestamp),
  `format`, `template_version`, `source_filename`, `sha256`.

## Validation rules

1. Required columns present exactly once.
2. Each row: at most one of R/A/C/I flags set in wide form; in
   compact form exactly one RACI value.
3. **Single Accountable per activity** enforced post-parse —
   violations are errors, not warnings.
4. Unknown `Role`/`Person` → routed to matching, never auto-created
   without confirmation.
5. Duplicate `(Activity, Person)` rows → flagged as duplicates.
6. Type errors collected per-row; import proceeds only if zero
   errors (warnings allowed).

## Duplicate / missing-value handling

- Duplicate rows: reported in error_report; excluded from import.
- Missing optional values: imported as NULL.
- Missing required values: row-level error with row number.

## Error reporting

Structured `error_report` JSON on `import_jobs`:
`{ row, column, code, message, severity }` — codes:
`MISSING_COL`, `BAD_VALUE`, `MULTI_A`, `DUP_ROW`, `UNKNOWN_ROLE`,
`UNKNOWN_PERSON`, `FILE_CORRUPT`, `UNSUPPORTED_FORMAT`.
User downloads report as CSV-free JSON + UI table.

## Version identification & file preservation

- `template_version` semver embedded in template metadata sheet
  (XLSX doc properties / ODS meta fields).
- Original uploaded file preserved in object storage
  (`original_files`); DB stores reference + sha256 only.
- Export produces same template structure with current data;
  round-trip export→import must be lossless for supported fields.

## Import/export compatibility

- Export uses identical column spec → import accepts own exports.
- ODS export via odfpy write API; XLSX via openpyxl.
- Round-trip test matrix required in M03 (T2):
  XLSX→import, ODS→import, export XLSX→import, export ODS→import.

## Proposed downloadable templates

Two starter templates (generated server-side, not stored files):

1. `raci-template-wide.xlsx/.ods` — wide R/A/C/I columns + example
   row marked clearly as SAMPLE (stripped on import? No — example
   rows use `Activity="EXAMPLE — delete me"` convention documented
   in template README sheet).
2. `raci-template-compact.xlsx/.ods` — compact RACI column form.

Template generation is a `spreadsheet` module responsibility;
specification only at this stage.
