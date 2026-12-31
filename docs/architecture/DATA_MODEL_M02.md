# DATA MODEL — M02 PostgreSQL Design (PROPOSED)

> **STATUS: APPROVED — Brian's DEVIN-022 ratification (2026-12-31); see docs/governance/M02_DOCUMENT_RATIFICATION_PACKETS.md (issues #11/#13/#15 — schema, ER
> model, audit-event design; Q2/Q3/Q5 originally directional
> DEVIN-009).**
> Planning only — no migrations created. Supersedes/extends the
> draft `DATA_MODEL.md` entity list with relational detail.

Conventions: `id uuid PK default gen_random_uuid()`, `created_at`/
`updated_at timestamptz`, soft references avoided; all FKs enforced.

## Core tables

### identity & access

```sql
users(
  id uuid PK,
  email citext UNIQUE NOT NULL,
  display_name text NOT NULL,
  status text CHECK (status IN ('active','disabled')),
  created_at, updated_at
)

app_roles(
  code text PK,               -- 'U01','U02','U03','U04' ONLY
  description text
)

user_roles(
  id uuid PK,               -- surrogate PK (migration 0004)
  user_id uuid FK->users,
  role_code text FK->app_roles,
  scope_type text NULL,     -- 'org'|'project'|'matrix'; NULL=global
  scope_id uuid NULL,
  granted_by uuid FK->users,
  granted_at timestamptz,
  UNIQUE NULLS NOT DISTINCT (user_id, role_code, scope_type, scope_id),
  CHECK ((scope_type IS NULL) = (scope_id IS NULL))
)

sessions(
  id uuid PK,
  user_id uuid FK->users,
  token_hash bytea UNIQUE,    -- hashed, never raw token
  expires_at timestamptz,
  revoked_at timestamptz NULL,
  created_at
)

signatory_grants(         -- Q3: explicit, scoped, time-limited,
                          -- audited delegation (DEVIN-009)
  id uuid PK,
  user_id uuid FK->users,           -- delegate (signatory)
  scope_type text,            -- 'global'|'org'|'project'|'matrix'|'transfer'
  scope_id uuid NULL,
  granted_by uuid FK->users NOT NULL,
  granted_at timestamptz NOT NULL DEFAULT now(),
  valid_from timestamptz NOT NULL DEFAULT now(),
  valid_until timestamptz NOT NULL,  -- D3: default granted_at + 90 days
  renewal_count int NOT NULL DEFAULT 0,  -- D3: each renewal +1, audited
  revoked_at timestamptz NULL,
  revoked_by uuid NULL FK->users,
  revoke_reason text NULL,
  -- IMPLEMENTED: UNIQUE NULLS NOT DISTINCT (migration 0003) —
  -- global grants (scope_id NULL) are still unique per user+scope.
  UNIQUE (user_id, scope_type, scope_id)
)
```

> **Implementation note (Cycle 4):** migration `0004` replaced the
> Cycle-3 `(user_id, role_code)` PK with a surrogate `id` PK plus
> `UNIQUE NULLS NOT DISTINCT (user_id, role_code, scope_type,
> scope_id)` and `ck_user_role_scope_pair` (scope pair must be both
> NULL or both set). Same role may now be held at multiple distinct
> scopes; exact duplicates — including duplicate global grants —
> are still rejected. Downgrade restores the Cycle-3 PK and fails
> loudly if multi-scope rows exist (by design).

### RACI domain

```sql
organizations(id uuid PK, name text, parent_id uuid NULL FK)
projects(id uuid PK, org_id uuid FK, name text, status text)

raci_matrices(
  id uuid PK,
  project_id uuid FK->projects,
  name text NOT NULL,
  status text CHECK (status IN ('draft','locked','archived')),
  locked_by uuid NULL FK->users,
  locked_at timestamptz NULL,
  created_by uuid FK->users,
  created_at, updated_at
)

raci_rows(          -- activities/tasks
  id uuid PK,
  matrix_id uuid FK->raci_matrices,
  seq int NOT NULL,
  name text NOT NULL,
  description text,
  UNIQUE (matrix_id, seq)
)

persons(            -- assignable individuals (may differ from users)
  id uuid PK,
  display_name text NOT NULL,
  email citext NULL,
  user_id uuid NULL FK->users   -- optional link to login
)

roles(              -- RACI responsibility roles/facilitators
  id uuid PK,
  name text NOT NULL,
  description text
)

assignments(
  id uuid PK,
  row_id uuid FK->raci_rows,
  person_id uuid FK->persons,
  raci_value char(1) CHECK (raci_value IN ('R','A','C','I','N')),
  UNIQUE (row_id, person_id),
  -- enforced: exactly one 'A' per row via partial unique index:
  -- CREATE UNIQUE INDEX one_accountable ON assignments(row_id)
  --   WHERE raci_value='A';
)
```

### Versioning (D1 — version-scoped integrity, DEVIN-010)

```sql
raci_versions(
  id uuid PK,
  matrix_id uuid FK->raci_matrices,
  version_no int NOT NULL,
  status text CHECK (status IN ('draft','published','superseded')),
  snapshot jsonb NOT NULL,       -- immutable full-matrix snapshot
  snapshot_hash bytea NOT NULL,  -- integrity check
  published_by uuid NULL FK->users,
  published_at timestamptz NULL,
  created_from_draft uuid NULL,
  UNIQUE (matrix_id, version_no)
)
-- IMMUTABILITY: no UPDATE/DELETE granted on published rows;
-- enforced via trigger + revoked privileges.

-- D1: normalized, version-scoped copies written ATOMICALLY at
-- publish time. These are the queryable integrity boundary —
-- the jsonb snapshot alone is not sufficient for uniqueness
-- enforcement or line-level audit queries.
raci_version_rows(
  id uuid PK,
  version_id uuid FK->raci_versions,
  seq int NOT NULL,
  name text NOT NULL,
  UNIQUE (version_id, seq)
)

raci_version_assignments(
  id uuid PK,
  version_row_id uuid FK->raci_version_rows,
  person_id uuid FK->persons,
  raci_value char(1) CHECK (raci_value IN ('R','A','C','I','N')),
  UNIQUE (version_row_id, person_id)
)
-- D1 uniqueness boundary: exactly one 'A' per version_row:
-- CREATE UNIQUE INDEX one_accountable_v
--   ON raci_version_assignments(version_row_id)
--   WHERE raci_value='A';
```

**Publish transaction (atomic):** lock matrix → validate live
`assignments` (exactly one `A` per `raci_rows` row) → insert
`raci_versions` + `raci_version_rows` + `raci_version_assignments`
in ONE transaction → mark prior published version `superseded` →
emit `raci.publish` audit event. Any failure rolls back everything;
no partial version can exist.

**Draft vs published boundary:** live `assignments`/`raci_rows`
serve the editable draft only; published truth lives exclusively
in `raci_version_*` tables + snapshot. A draft's single-`A` index
(`one_accountable` on `assignments(row_id)`) protects editing but
is NOT a substitute for published-version integrity — D1 requires
BOTH layers.

### Spreadsheet & matching

```sql
import_jobs(
  id uuid PK,
  matrix_id uuid FK->raci_matrices NULL,
  uploader_id uuid FK->users NOT NULL,   -- PR-06
  original_file_id uuid FK->original_files,
  format text CHECK (format IN ('xlsx','ods')),
  status text CHECK (status IN ('uploaded','validating','ready',
                                 'importing','completed','failed')),
  imported_at timestamptz NULL,          -- PR-05
  row_count int, error_report jsonb,
  created_at
)

original_files(
  id uuid PK,
  storage_key text NOT NULL,   -- object storage ref, NOT in DB
  filename text, mime_type text, size_bytes bigint,
  sha256 bytea NOT NULL,
  uploaded_by uuid FK->users,
  uploaded_at timestamptz,
  retention_class text          -- links to retention policy
)

match_proposals(
  id uuid PK,
  import_job_id uuid FK->import_jobs,
  import_row jsonb NOT NULL,
  target_type text, target_id uuid NULL,
  confidence numeric(4,3),
  status text CHECK (status IN ('pending','confirmed','rejected')),
  confirmed_by uuid NULL FK->users,
  confirmed_at timestamptz NULL
)

reconciliation_items(
  id uuid PK,
  import_job_id uuid FK->import_jobs,
  kind text,                    -- 'missing','extra','conflict',
                                -- 'duplicate','type_mismatch'
  detail jsonb,
  resolution text CHECK (resolution IN
    ('pending','accepted','rejected','manual_entry')),
  resolved_by uuid NULL FK->users
)
```

### Ownership & approvals

```sql
ownership_transfers(
  id uuid PK,
  row_id uuid FK->raci_rows,
  from_person_id uuid FK->persons,
  to_person_id uuid FK->persons,
  status text CHECK (status IN
    ('draft','submitted','pending_approval','approved','rejected',
     'returned','canceled','superseded')),
  current_revision int NOT NULL DEFAULT 1,
  created_by uuid FK->users,
  created_at, updated_at
)

approval_requests(      -- D2: one request PER revision; immutable
                        -- once routed (DEVIN-010)
  id uuid PK,
  transfer_id uuid FK->ownership_transfers,
  revision int NOT NULL,         -- binds signatures to EXACT revision
  required_signatory_ids uuid[], -- designated signatories at routing
  owner_accept_required boolean NOT NULL DEFAULT true,  -- D2
  status text CHECK (status IN
    ('pending','approved','rejected','returned','superseded',
     'canceled')),
  routed_by uuid FK->users,
  routed_at timestamptz,
  UNIQUE (transfer_id, revision)  -- one live request per revision
  -- IMPLEMENTED (0002): approval_request_guard trigger freezes ALL
  -- non-status columns on UPDATE and denies DELETE; status values
  -- limited by CHECK. KNOWN LIMITATION (M02-IMPL-3): routed_by /
  -- routed_at are non-status columns, so they are frozen at INSERT —
  -- the M06 transfer service must populate them at request creation
  -- or the guard must be revised under change control. Status
  -- transition VALIDITY (which status may follow which) is a
  -- service-layer concern deferred to M06.
)

approval_policies(      -- D2/D4: configurable quorum policy
  id uuid PK,
  scope_type text,            -- 'global'|'org'|'project'|'matrix'
  scope_id uuid NULL,
  min_primary_signatories int NOT NULL DEFAULT 1,     -- G1 approved
  min_secondary_signatories int NOT NULL DEFAULT 0,   -- G1 approved
  owner_acceptance_required boolean NOT NULL DEFAULT true,  -- G1/D2
  effective_from timestamptz,
  effective_until timestamptz NULL,
  created_by uuid FK->users
  -- G1 APPROVED DEFAULT (DEVIN-011): 1 primary + owner
  -- acceptance + 0 secondary; scoped overrides are data,
  -- changeable without code deploys.
)

signatures(
  id uuid PK,
  approval_request_id uuid FK->approval_requests,
  signatory_user_id uuid FK->users NOT NULL,  -- identity preserved
  signatory_grant_id uuid NULL FK->signatory_grants,
  decision text CHECK (decision IN
    ('approve','reject','return','accept')),  -- 'accept' = incoming
    -- accountable-owner acceptance (D2, mandatory)
  approval_request_id uuid NOT NULL
    REFERENCES approval_requests(id),
  revision int NOT NULL,          -- D2: denormalized exact-revision
                                  -- binding; composite FK to
                                  -- approval_requests(id, revision)
                                  -- enforces match at DB boundary
                                  -- (implemented DEVIN-013/0002)
  comment text,
  signed_at timestamptz NOT NULL DEFAULT now(),  -- PR-21 timestamped
  UNIQUE (approval_request_id, signatory_user_id)
)

admin_reassignments(
  id uuid PK,
  row_id uuid FK->raci_rows,
  from_person_id uuid FK->persons,
  to_person_id uuid FK->persons,
  initiated_by uuid FK->users NOT NULL,
  authorized_by uuid FK->users NOT NULL,   -- PR-22 independent auth
  reason text NOT NULL,
  audit_event_id uuid FK->audit_events,
  created_at
)
```

### Audit & preferences

```sql
audit_events(
  id uuid PK,
  actor_user_id uuid NULL FK->users,
  actor_role text,
  action text NOT NULL,          -- e.g. 'raci.publish','transfer.sign'
  entity_type text NOT NULL,
  entity_id uuid NOT NULL,
  before_ref jsonb NULL,
  after_ref jsonb NULL,
  request_id text,               -- correlates to API request
  created_at timestamptz NOT NULL DEFAULT now()
  -- APPEND-ONLY: INSERT-only grants; no UPDATE/DELETE.
)

user_preferences(
  user_id uuid PK FK->users,
  theme text, color_scheme text,
  font_size text CHECK (font_size IN ('small','medium','large',
    'x-large')),
  high_contrast boolean DEFAULT false,
  reduced_motion boolean DEFAULT false,
  updated_at
)
```

## Constraints & rules summary

- **Immutability:** `raci_versions` (published), `audit_events`,
  `signatures`, `original_files` — INSERT-only; enforced by
  triggers + revoked UPDATE/DELETE privileges.
- **Concurrency:** `version_no` optimistic checks; `raci_matrices`
  has `xmin`-based or explicit `version` column for
  concurrent-change detection (PR-20); import applies use
  `SELECT ... FOR UPDATE` on target rows.
- **Integrity:** single Accountable per row (partial unique index);
  signatures bind `revision` so stale approvals can't apply to
  edited transfers.
- **Indexing:** `audit_events(entity_type, entity_id)`,
  `audit_events(actor_user_id)`, `audit_events(created_at)`,
  `assignments(row_id)`, `import_jobs(matrix_id)`,
  `match_proposals(import_job_id,status)`,
  `ownership_transfers(status)`.
- **Retention:** `original_files.retention_class` defers to
  retention policy — **durations remain OPEN (Q5/R-07)**;
  `legal_hold` class blocks purge (see AUDIT_RETENTION.md).
- **Q2 scope model (approved):** org → project → individual-RACI
  scopes; narrower overrides broader, never widens (AUTHZ_MODEL.md).

## DEVIN-009 integrity review (Task 4 findings)

Reviewed against the five required safeguards. No migrations; these
are design confirmations + proposed DB tests.

1. **Single Accountable per row AND version — RESOLVED (D1,
   DEVIN-010).** Live draft: `one_accountable` partial unique index
   on `assignments(row_id)`. Published versions: normalized
   `raci_version_rows`/`raci_version_assignments` written atomically
   at publish, with `one_accountable_v` partial unique index on
   `(version_row_id) WHERE raci_value='A'` — historical versions
   coexist, each independently constrained. jsonb snapshot retained
   for tamper-evidence hash, not as the uniqueness boundary.
   - *Proposed tests:* publish rejects snapshot with 0 or 2+ `A`
     per row; historical versions each retain their own single `A`.
2. **Published-version immutability — PASS (design).** INSERT-only
   grants + trigger on `raci_versions`; edits create a new draft
   revision (`created_from_draft` chain). *Test:* UPDATE/DELETE on
   published row fails at DB privilege level.
3. **Signature↔revision binding — PASS w/ gap noted.**
   `approval_requests.revision` + `signatures → approval_request`
   binds signatures to a revision. **Gap:** on `current_revision++`
   the prior `approval_request` must be marked `superseded` and a
   new request issued — state machine already specifies stale
   approvals can't carry over; add explicit transition + test.
4. **Audit/version/signature immutability at DB boundary — PASS
   (design).** App DB role gets INSERT+SELECT only on
   `audit_events`, `signatures`, published `raci_versions`;
   enforcement is privilege+trigger, not app code. *Test:* direct
   SQL UPDATE as app role fails.
5. **Atomic transfer + optimistic concurrency — PASS (design).**
   Transfer apply uses single transaction: lock row (`FOR UPDATE`),
   check `expected_version`/`xmin`, write assignments + audit event
   together; stale version → 409, no partial writes. *Test:*
   concurrent-submit race yields exactly one success.

**Remaining unresolved schema choices:** `persons` vs `users`
merge; OIDC column names finalization.
*(RESOLVED DEVIN-013/Cycle 2: composite FK
`(approval_request_id, revision) → approval_requests(id, revision)`
implemented on `signatures` — see migration `0002` and
`test_ownership_db.py` direct-DB tests.)*

## DEVIN-010 test specifications (D1–D3, synthetic data)

**D1 — version-scoped Accountable:**
- *Valid:* matrix M v1 published with row R1 → person P1='A';
  later draft changes P1→P2 and publishes v2. DB holds v1(P1=A)
  AND v2(P2=A) simultaneously — both valid, no conflict.
- *Invalid:* publish attempt where a version_row has two 'A'
  assignments → transaction aborts, no `raci_versions` row, no
  `raci_version_*` rows (atomicity verified by row counts).
- *Invalid:* direct INSERT of second 'A' into
  `raci_version_assignments` → unique-index violation.
- *Negative:* UPDATE/DELETE on `raci_version_assignments` as app
  role → privilege denied.

**D2 — revision binding & quorum:**
- Signature on `approval_request(revision=1)` after transfer
  resubmits at revision=2 → request auto-`superseded`; signature
  cannot satisfy revision-2 quorum.
- Transfer reaches APPROVED only with owner `accept` signature +
  configured quorum met; missing either → stays PENDING_APPROVAL.
- Proposer/incoming-owner self-accept or self-sign → 403.

**D3 — delegation expiry/renewal:**
- Sign with grant where `now() > valid_until` → 403 + audit denial.
- Renewal: grant-admin extends `valid_until` (max +90d per D3
  default), `renewal_count++`, `signatory.renew` audit event with
  before/after timestamps; renewal by non-grant-admin → 403.
- Revoked grant (`revoked_at` set) → 403 regardless of validity
  window.
