# DATA MODEL — Open RACI Manager

> **STATUS: SUPERSEDED — retained for history.** The
> authoritative model is `DATA_MODEL_M02.md` (APPROVED,
> DEVIN-022, issues #11/#13). Correction per ratification
> packet #11.

## Core entities

| Entity | Key fields | Notes |
|--------|-----------|-------|
| Person | id, display_name, email, status | Individuals assignable to activities |
| Role | id, name, description | Functions persons can hold |
| Activity | id, matrix_id, name, description | Discrete work item |
| Assignment | id, activity_id, person_id, raci_value | R/A/C/I or unassigned |
| RaciMatrix | id, name, owner_person_id, status | Container of activities |
| RaciVersion | id, matrix_id, version_no, published_at, published_by | Immutable snapshot |
| ImportJob | id, source_ref, status, created_by | Spreadsheet import run |
| MatchSuggestion | id, import_row_id, target_entity, confidence, status | Human-confirmed or rejected |
| OwnershipTransfer | id, activity_id, from_person_id, to_person_id, status, signed_off_by, signed_off_at | Requires sign-off |
| AuditRecord | id, actor_id, action, entity_type, entity_id, payload, created_at | Append-only, immutable |
| FeatureFlag | key, enabled, scope | Gates AI and experimental features |

## Integrity rules

1. `RaciVersion` rows are never updated or deleted once published.
2. `AuditRecord` is append-only; corrections are new records.
3. Every `Assignment` references exactly one `Activity`.
4. Every `Activity` belongs to exactly one `RaciMatrix`.
5. `OwnershipTransfer` cannot reach `effective` status without
   `signed_off_by` and `signed_off_at`.
6. `MatchSuggestion` cannot be applied without human confirmation
   (status transition recorded in audit).

## Open questions for Brian

- Whether persons/roles are org-scoped or matrix-scoped.
- Retention policy for import source files (do not store
  confidential data — synthetic only in tests).
