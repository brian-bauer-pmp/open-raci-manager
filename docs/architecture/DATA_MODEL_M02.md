# DATA MODEL — M02 PostgreSQL Design (PROPOSED)

> **STATUS: PROPOSED — Q2/Q3/Q5 directionally approved by Brian
> (DEVIN-009); schema details pending approval.**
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
  user_id uuid FK->users,
  role_code text FK->app_roles,
  scope_org_id uuid NULL,     -- optional org scoping
  granted_by uuid FK->users,
  granted_at timestamptz,
  PRIMARY KEY (user_id, role_code, scope_org_id)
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
  valid_until timestamptz NULL,     -- NULL = no expiry (policy TBD)
  revoked_at timestamptz NULL,
  revoked_by uuid NULL FK->users,
  revoke_reason text NULL,
  UNIQUE (user_id, scope_type, scope_id)
)
```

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

### Versioning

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
```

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

approval_requests(
  id uuid PK,
  transfer_id uuid FK->ownership_transfers,
  revision int NOT NULL,         -- binds signature to revision
  required_signatory_ids uuid[], -- designated signatories
  status text,
  due_at timestamptz NULL
)

signatures(
  id uuid PK,
  approval_request_id uuid FK->approval_requests,
  signatory_user_id uuid FK->users NOT NULL,  -- identity preserved
  signatory_grant_id uuid NULL FK->signatory_grants,
  decision text CHECK (decision IN
    ('approve','reject','return','accept')),  -- 'accept' = incoming
    -- accountable-owner acceptance (Q4, mandatory)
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

1. **Single Accountable per row AND version — CONDITIONAL.**
   `one_accountable` partial unique index is on `assignments(row_id)`
   — correct for the *live draft* (one assignment set per row).
   Published versions are immutable jsonb snapshots, so per-version
   uniqueness is enforced at **publish time** by validating the
   snapshot contains exactly one `A` per row, plus `snapshot_hash`.
   *Unresolved schema choice:* if versioned row-level queries are
   later required, `assignments` needs `version_id` and the index
   must become `(version_id, row_id)`. Documented; not silently
   assumed.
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

**Remaining unresolved schema choices:** version-scoped assignments
(above); `persons` vs `users` merge; quorum storage location
(policy table vs config); OIDC column names finalization.
