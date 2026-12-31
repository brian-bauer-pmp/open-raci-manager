# M03a THREAT MODEL UPDATE — Spreadsheet Parsing (synthetic scope)
Version: 0.1 | Status: PROPOSED — linked to open issue #37 (NOT
closed; production threat model remains M06/D-09 decision) |
Date: 2026-12-31 | Scope: M03a in-memory parser/validator/staging
only. Production imports remain disabled regardless of test
results.

## Assets

- Host process integrity (parser runs in-process)
- Canonical row data correctness (integrity of staged output)
- Availability (CPU/memory during parse)
- Confidentiality of any embedded personal data in files

## Threats & mitigations (implemented in M03a)

| Threat | Vector | Mitigation (code) | Negative test |
|---|---|---|---|
| Decompression bomb | zip entry/uncompressed size | ODS: 64MiB total/32MiB entry caps; XLSX: openpyxl read_only + pipeline byte cap | test_d2_oversized_file_fatal; ODS caps unit-covered |
| Billion laughs / XXE | DOCTYPE/ENTITY in content.xml | head-scan rejects `<!DOCTYPE`/`<!ENTITY` before ET parse | test_d2_ods_doctype_rejected |
| Macro execution | vbaProject.bin / ODS Basic scripts | XLSX: vbaProject.bin rejection; ODS: Basic/.xba/scripts entry rejection | test_d2_macro_content_rejected |
| Formula injection | `=`,`+`,`-`,`@` cells | data_only=True → cached values only, never evaluated; export-side guard is M03b | covered by adapter design + D1 tests |
| External links | ODS/XLSX external refs | not resolved by parsers (values only) | design note; M03b export guard pending |
| Path traversal | filename handling | no filesystem writes at all (in-memory staging) | test_d3_no_filesystem_writes |
| Temp-file leakage | staging | zero temp files; in-memory only; cleanup() verified | test_d1_session_cleanup, test_d3_context_manager |
| Partial persistence | mid-parse failure | no DB writes anywhere in M03a; staged rows only after full validation pass per sheet | test_d2_* staged_rows==[] assertions |
| Resource exhaustion | huge row/col counts | provisional caps 50k rows/128 cols/16 sheets (B-06 PROPOSED) | _sheet_guards + tests |
| Supply chain | new dependency | openpyxl==3.1.5 pinned, MIT, widely used; odfpy NOT added (B-02 conditional); requirements.txt diff is one line | WP1 scope map |
| Data leakage | personal data in files | synthetic fixtures only; no logging of cell contents; result.to_dict emits metadata not raw cells | design review |

## Known limitations (documented, accepted for M03a)

- ODS parser is stdlib-bounded, not odfpy — nested tables are
  flattened into the parent sheet's row list (synthetic-fixture
  scope; production parser decision remains B-02).
- XLSX shared-strings/styles are handled by openpyxl; exotic
  features (charts, pivot) are ignored — only cell values read.
- Provisional size limits are NOT approved product limits (B-06).

## Unresolved → #37 carryforward

- Full application threat model (authz surfaces, API, DB) — #37
  stays OPEN, M06/D-09 timing.
- Production-import threat review required before any real
  user-file processing (blocked by B-05/#51 anyway).
