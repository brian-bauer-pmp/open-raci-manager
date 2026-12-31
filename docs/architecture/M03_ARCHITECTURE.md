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

## 6. Dependency assessment (PROPOSED — evidence needed)

| Lib | Use | License | Maintenance evidence | Risk |
|---|---|---|---|---|
| openpyxl | XLSX read/write | MIT | Active (2.x releases) | low |
| ezodf | ODS read | GPL-family — **license flag** | stale (~2015-era) | HIGH — recommend replace |
| odfpy | ODS read/write | Apache-2.0 | maintained | preferred alternative |
| pandas | optional tabular | BSD | active | adds weight; optional |

**Decision B-02 for Brian:** recommend `openpyxl` (XLSX) +
`odfpy` (ODS) — both permissive licenses, maintained.
ezodf appears in ROADMAP stack note but is absent from
requirements.txt and carries license/maintenance risk;
recommend NOT adopting it. **No license claim treated as
approved — verification required before dependency pin.**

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
