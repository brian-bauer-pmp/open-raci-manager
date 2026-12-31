# M03 ARCHITECTURE PROPOSAL — Spreadsheet Integration
Version: 0.1 | Status: **PROPOSED — awaiting Brian approval** |
Owner: Brian Bauer | Author: Devin | Date: 2026-12-31
Baseline: `main` @ da48b2b | Implements planning only — no code.
Aligns with APPROVED M02 docs: ARCHITECTURE.md, MODULES.md,
DATA_MODEL_M02.md, AUTHZ_MODEL.md, TESTING_ARCHITECTURE.md,
OWNERSHIP_STATE_MACHINE.md, PERMISSIONS.md.

## 1. Module placement (extends approved module map)

New bounded module **`spreadsheet-ingest`** inside the modular
monolith (per ARCHITECTURE.md — no new deployable):

| Component | Responsibility | Data ownership |
|---|---|---|
| `parser-xlsx` / `parser-ods` | Format-specific readers → canonical rows | none (stateless) |
| `serializer-xlsx` / `serializer-ods` | Canonical model → format writers | none |
| `canonical-model` | Versioned row/cell schema (the contract) | none |
| `staging` | ImportJob state machine + staged rows | import_jobs, import_staged_rows (NEW tables — M03 migration, not yet created) |
| `validation` | Rule engine → error taxonomy | reads canonical rows |
| `matching-bridge` | Emits MatchSuggestion records (M02 entity exists) | match_suggestions (exists) |
| `export` | RACI version → file download | reads raci_versions (read-only) |
| `audit-bridge` | Emits audit_events per transition | audit_events (exists) |

## 2. Canonical row model (PROPOSED)

```mermaid
flowchart LR
  subgraph Input
    XLSX[XLSX file] --> PX[parser-xlsx]
    ODS[ODS file] --> PO[parser-ods]
  end
  PX --> CM[canonical-model]
  PO --> CM
  CM --> ST[staging rows]
  ST --> VAL[validation pipeline]
  VAL -->|errors| ERR[error report]
  VAL -->|clean| REV[review queue]
  REV -->|human confirm| MATCH[match_suggestions]
  REV -->|accept| DRAFT[draft raci rows]
  DRAFT --> VER[raci_versions on publish]
  subgraph Export
    VER --> SE[serializer]
    SE --> XL[XLSX out] & OD[ODS out]
  end
```

CanonicalRow (PROPOSED fields): `sheet`, `row_number`,
`activity_name`, `person_ref` (raw string), `role_code`
(R/A/C/I), `notes`, `raw_cells[]`, `source_location`.
Unknown/extra columns preserved in `raw_cells` for round-trip.

### 2a. Person/role resolution rules (added DEVIN-024 full review, R-06/P05)

PROPOSED semantics for mapping spreadsheet `person_ref`/`role_code`
to canonical entities — to be ratified with REQ-05..07:

- **Exact match first:** normalized (case/whitespace/diacritic-
  folded) equality against persons/roles tables.
- **Ambiguous (2+ candidates):** emit MatchSuggestion record;
  NEVER auto-accept (REQ-07/B-04).
- **No match:** row flagged `IMP-REF-*`; optional "create-new"
  flag per mapping contract creates a *draft* person/role only —
  never silently.
- **Role codes:** strict enum R/A/C/I; synonyms rejected unless
  mapping spec defines them.
- **Activity names:** duplicate detection within file + against
  target matrix scope; duplicates → warning, never merge.

## 3. Import pipeline states (extends ImportJob)

```
UPLOADED → VALIDATING → REVIEW → IMPORTED
                │            │
                └→ FAILED    └→ CANCELLED (safe terminal)
```

- Validation is read-only against canonical rows; **no RACI
  tables touched until human accepts staged rows** (REQ-08/13).
- Atomicity: staged rows + job status commit in one transaction;
  fatal parse error → job FAILED, zero staged rows persisted.
- Cancel → CANCELLED; retry = new job (REQ-26).

## 4. Error taxonomy (PROPOSED)

| Code prefix | Class | Example | Severity |
|---|---|---|---|
| `IMP-FMT-*` | format/parse | corrupt zip, unsupported version | fatal (job) |
| `IMP-COL-*` | mapping | missing required column | fatal (job) |
| `IMP-ROW-*` | row validation | bad role enum, dup activity | error (row) |
| `IMP-REF-*` | referential | unknown person/role | error or suggest-match |
| `IMP-AMB-*` | ambiguity | person name matches 2+ | warning → match queue |
| `IMP-SEC-*` | security | formula injection, oversize | fatal (job) |
| `IMP-IO-*` | storage | write failure, timeout | fatal (job) |

Every error: `{code, severity, sheet, row, field, message,
suggestion}` — machine-readable (REQ-25).

## 5. Security controls (mapped to REQ-20..24)

- Parse in memory with hard caps (REQ-21); no eval of formulas;
  openpyxl `data_only` read (formulas → cached values only,
  flagged in loss manifest).
- Export: prefix cells starting with `=`,`+`,`-`,`@` with `'`
  (formula-injection guard); strip document metadata on
  export where format allows.
- Uploads: MIME + magic-byte check, size cap, randomized
  storage names, no path passthrough.
- Audit: `import.uploaded/validated/failed/imported/cancelled`
  events with actor + job id.

## 6. Dependency assessment (CORRECTED per ADR-006 + Brian's
DEVIN-024 final corrections)

Authoritative prior art: **ADR-006** already evaluated ODS
libraries — ezodf is **MIT** (LICENSE.txt; residual caveat: GPL
text reported in `__init__.py`, issue #34, unverified — moot
unless reconsidered), **unmaintained since ~2015** (last release
0.3.2) → rejected on maintenance grounds, not license. odfpy is
**dual-licensed GPL-2.0-or-later OR Apache-2.0** (upstream
README "REDISTRIBUTION LICENSE"); **Apache-2.0 elected** per
ADR-006. openpyxl is MIT. License ≠ maintenance — both factors
assessed separately.

| Lib | Use | License (verified) | Maintenance evidence | Risk |
|---|---|---|---|---|
| openpyxl | XLSX read/write | MIT | Active (2.x releases) | low |
| ezodf 0.3.2 | ODS read | MIT (caveat: GPL text in `__init__.py` unverified, ezodf issue #34) | unmaintained since ~2015 | MEDIUM — rejected on maintenance, not license |
| odfpy | ODS read/write | **GPL-2.0+ OR Apache-2.0 (dual)** — Apache-2.0 elected | low-but-alive; ODF 1.2 (not 1.3) | MEDIUM — round-trip tests required |
| pandas | optional tabular | BSD | active | adds weight; optional |

Sources: github.com/T0ha/ezodf (LICENSE.txt),
github.com/eea/odfpy README, github.com/krellixlabs/openpyxl
LICENCE.rst; repo ADR-005/ADR-006.

**Decision B-02/D-18 — Brian's CONDITIONAL DIRECTION (recorded
2026-12-31):** prefer `odfpy` for ODS evaluation, conditional on
documented XLSX/ODS compatibility, round-trip fixtures, supported
Python environment, and security/legal/license review. **This is
NOT approval to add/install any production dependency, and NOT a
compatibility claim — no dependency tests have been executed.**

## 7. Diagrams (version-controlled, Mermaid)

### 7.1 System context
```mermaid
flowchart TB
  U[Admin/Contributor] -->|upload/download| API[FastAPI api/v1]
  API --> ING[spreadsheet-ingest module]
  ING --> DB[(PostgreSQL)]
  ING --> FS[staging file store]
  DB --> AUD[(audit_events)]
  Note1[M04 GUI consumes review contract later]
```

### 7.2 Round-trip fidelity contract
```mermaid
flowchart LR
  V[raci_version] -->|export| F1[XLSX] -->|import| S1[staged rows]
  V -->|export| F2[ODS] -->|import| S2[staged rows]
  S1 --> CMP{semantic diff}
  S2 --> CMP
  CMP -->|match| OK[round-trip PASS]
  CMP -->|diff| LOSS[loss manifest entry]
```

**Loss-manifest acceptance rubric (added DEVIN-024 full review,
R-10/V02 — PROPOSED, needs V02 sign-off):**

| Loss class | Acceptable? | Manifest entry required |
|---|---|---|
| RACI semantics (roles, assignments, activity names) | NEVER lossy — diff must be empty | n/a (FAIL if lost) |
| Unicode text | NEVER lossy | n/a (FAIL if lost) |
| Formatting/styles (fonts, colors, col widths) | Best-effort; documented | yes, per-feature |
| Formulas | Values preserved + warning | yes, per-cell |
| Merged cells / hidden rows | Structure note | yes, per-region |
| Document metadata (author, dates) | Stripped on export (privacy) | summary entry |
| Macros / external links | Never preserved; file rejected if dangerous | rejection reason |

Any UNDOCUMENTED difference = round-trip FAIL.

Preservation rules (PROPOSED): RACI semantics 100%; Unicode
names 100%; formatting/styles best-effort→documented loss;
formulas → values + warning; macros → never; metadata →
stripped on export (privacy).

## 8. Integration & backward-compat risks

| Risk | Gate |
|---|---|
| New staging tables change DATA_MODEL_M02 | M03 migration + DATA_MODEL update (Brian approval) |
| ImportJob entity exists but state machine new | extend, don't break existing rows |
| MatchSuggestion semantics M05 | contract freeze in M03; M05 builds workflow |
| Export must not mutate versions | read-only path enforced by tests |

## 9. Decision gates for Brian

B-01 format scope · B-02 ODS library · B-03 file storage ·
B-04 match depth · B-05 retention (#51) · B-06 size defaults —
see M03_REQUIREMENTS.md §Open decisions.
