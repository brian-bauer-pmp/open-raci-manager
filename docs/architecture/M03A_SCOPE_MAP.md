# M03a IMPLEMENTATION SCOPE MAP — Spreadsheet Foundation
Version: 0.1 | Status: **AUTHORIZED SCOPE — implementation** |
Owner: Brian Bauer | Author: Devin | Date: 2026-12-31
Authority: DEVIN-025 instructions (Brian confirmed PR #57
MERGED `99b6d51`; accepted R-02/R-05/R-07 records). Internal
split M03a/M03b under milestone M03 — NOT new milestones.

## In scope (WP2)

| Component | REQ coverage | Notes |
|---|---|---|
| Reader adapter contracts (XLSX via openpyxl, ODS via stdlib guarded parser) | REQ-01/02/03 partial | ODS real parsing uses stdlib zip+XML with entity/DOCTYPE rejection; odfpy NOT added — B-02/D-18 stays CONDITIONAL |
| Canonical normalized row model | REQ-05/06 basis | Maps to M02 RaciRow/Person/role concepts; no schema change |
| Deterministic validation + error taxonomy | REQ-05/06/07/25 | IMP-* codes; row/col locations; actionable messages |
| Ephemeral staging | REQ-08/09/26 partial | In-memory/tempdir only; deterministic cleanup; NO durable retention (B-05/#51) |
| Safe rejection | REQ-20/21/23 partial | size/entry caps, macro/formula/link guards, path safety; test-only limits marked PROPOSED |
| Templates + synthetic fixtures | REQ-01/02/04 partial | XLSX via openpyxl; ODS minimal writer; fixtures generated in tests |

## Explicit exclusions (NOT authorized)

- M03b: export serializers, round-trip pipeline, production
  import entrypoints, persistent ImportJob storage, DB tables.
- No API routes, no schema/migration changes, no GUI, no
  matching workflow (M05), no approval/audit writes (M06).
- No production file processing; synthetic fixtures only.
- odfpy NOT installed (B-02 conditional gate unmet — compatibility
  + license review evidence still required).
- B-06 limits are TEST-ONLY guards, not product enforcement.

## Dependency decisions

| Dep | Action | Basis |
|---|---|---|
| openpyxl 3.1.5 | **ADDED** to requirements.txt | MIT, stable (>7d), ADR-005 direction; XLSX read/write for templates+parsing |
| odfpy | **DEFERRED** | B-02 CONDITIONAL — needs compat/security/license review evidence first |
| ezodf | not used | unmaintained ~2015 (ADR-006) |

## Gates preserved

- B-05/#51: no source-file persistence anywhere; staging is
  memory/tempdir with guaranteed cleanup.
- #37: M03a threat-model update produced (WP3); issue stays OPEN.
- #36/#52/D-05/06/07: untouched, still tracked.
- Production imports: impossible — no entrypoint, no persistence.
