# STATUS — Open RACI Manager

**Last updated:** 2026-12-31 (DEVIN-012 Cycle 1)
**Current milestone:** M02 — Architecture and Data Model (IMPLEMENTATION CYCLE 1)
**Current phase:** DEVIN-012 authorized — foundation implementation on `m02/foundation-cycle1` (FastAPI+React/TS skeleton, Alembic migrations, atomic publish, roles/scoped signatory grants, foundation APIs, 20 tests passing, frontend scaffold verified via containerized Node). P12 persona addendum applied — review roster now 21. Awaiting PR review/merge by Brian; later cycles NOT authorized.

## Summary

- Repository verified: public, owner `brian-bauer-pmp`, default
  branch `main`.
- Development branch: `setup/initial-governance`.
- Governance, requirements (draft), architecture (draft), persona,
  testing, roadmap, and log documentation created.
- GitHub tracking configured: milestones M01–M07 created; issues
  #1–#7 filed; **Project #4 "Open RACI Manager"** created with all
  issues added and Status field set to required workflow statuses
  (Backlog → Done).
- Branch protection on `main` configured and verified: PR + 1
  approval required, `validate` status check required, admins
  enforced, no force pushes/deletions (ADR-001).
- DEVIN-002: added milestone completion policy, acceptance ledger,
  preserved product requirements (PR-01…PR-16), D2/D3 validation
  script; D1/D2/D3 all PASS locally. CI `validate` still queued.
- DEVIN-004: risk register fully reviewed (R-03/R-08 closed, R-09
  logged as external Actions incident); issue #7 closed; M02 backlog
  prepared as issues #9–#23 (all Backlog on Project #4); ADR-005
  technology stack proposal drafted (React+TS, FastAPI, PostgreSQL,
  Docker, pytest+Playwright, openpyxl+ezodf) — pending Brian.
- DEVIN-005: signatory permission corrected (designated signatories
  any role; no 5th role; self-approval banned); 16 senior SME
  personas documented (P01–P11, V01–V05); traceability reviewed
  (PR-01…25, decision traceability added); ADR-006 ODS library
  evaluation (odfpy recommended, GPL-2.0 caveat, ezodf rejected);
  risks R-10/R-11 closed, R-12/R-13 opened; SIGN-01…08 tests added.
- DEVIN-006: ADR-006 licensing corrected (odfpy dual GPL-2.0+ OR
  Apache-2.0 — Apache-2.0 elected; ezodf MIT but unmaintained);
  ADR-005 recorded as approved architecture direction for M02
  planning; signatory/SME/traceability verified consistent;
  ledger updated with proposed N/A dispositions for app-level
  testing; R-13 mitigated.
- DEVIN-007: Brian's decisions recorded — PR-01…25 baseline
  approved (effective on PR #8 merge); ADR-005 direction approved;
  ADR-006 confirmed (odfpy/Apache-2.0); N/A dispositions for
  criteria 4–6 accepted. Issues #2/#9 closed; issue #1 updated.
  Brian declared M01 closed; **PR #8 remains unmerged** (validate
  check queued — Actions incident); issue #1 closed by Brian.
- DEVIN-008 (M02 planning only): 10 architecture docs drafted —
  MODULES, DATA_MODEL_M02, AUTHZ_MODEL, OWNERSHIP_STATE_MACHINE,
  SPREADSHEET_SPEC (resolves #4 spec-level, moved to M02),
  API_CONTRACTS, AUDIT_RETENTION, SECURITY_SCALABILITY,
  TESTING_ARCHITECTURE, M02_DECISION_PACKAGE + planning ledger.
  All PROPOSED; Q1–Q10 open decisions for Brian; issue #4 → M02,
  #16 linked. No implementation started.
- DEVIN-009: Brian's Q1–Q10 directional approvals recorded
  (M02_DECISION_CROSSWALK.md); AUTHZ_MODEL, DATA_MODEL_M02,
  OWNERSHIP_STATE_MACHINE (owner-acceptance mandatory), AUDIT_
  RETENTION, SECURITY_SCALABILITY, SPREADSHEET_SPEC, TESTING_
  ARCHITECTURE, decision package + ledger updated. DB-integrity
  review + NA-01…14 negative authz tests documented. M02 work
  isolated on `m02/architecture-planning`; PR #8 restored to
  M01-only content via revert 27daf1f. Remaining approvals:
  retention durations, perf numbers, quorum default, platform,
  IdP/KMS — see decision package §12.
- DEVIN-012 (M02 implementation Cycle 1, authorized by Brian):
  backend skeleton (FastAPI, config APP_ENV guard, least-privilege
  roles), Alembic 0001_foundation migration (verified upgrade +
  downgrade/upgrade), models for orgs/projects/users/roles/
  signatory grants/matrices/rows/assignments/immutable versions/
  audit events, publish service (atomic, optimistic concurrency,
  one-Accountable enforced at draft + published-version indexes),
  minimal RACI API with scope-filtered visibility, dev-only
  identity refused outside development, React+TS+Vite frontend
  scaffold (build verified via node:20-alpine), 26 pytest tests
  all passing against Docker Postgres. P12 addendum applied:
  SME roster now 21 (P01–P12, V01–V05); UI quality gates defined
  for M02/M04/M07; R-16 opened.
- Automated repository validation checks pass locally (D1/D2/D3 +
  negative test).

## Blockers / needs from Brian

1. Approve or amend draft requirements and architecture docs.
2. Select technology stack (BL-02).
3. Provide supported spreadsheet formats (BL-03).
4. Confirm branch protection settings / merge authority setup.
5. Review and merge the DEVIN-001 pull request (sole merge authority).

## Next steps (after M01 approval)

1. M02: finalize architecture, data model, API contracts.
2. M03: spreadsheet integration design.
3. Begin application scaffolding per approved stack.

- DEVIN-013 (M02 Cycle 2, authorized by Brian): PR #27 verified
  merged (fc3f245); branch `m02/foundation-cycle2`. Migration 0002
  adds ownership-transfer foundations + composite
  signature↔exact-revision FK (service-only gap closed);
  approval_requests status-only-update trigger; self-grant and
  SoD CHECKs; signatory ancestor-scope authz; request-id
  problem+json, pagination, U02 audit summary; 46/46 tests pass
  (Cycle-2 corrections: deterministic lock-contention proof,
  per-field guard freeze tests, supersession binding tests,
  reconciled 21-persona matrix 12P/9C); frontend a11y token
  foundations. Awaiting PR review.

- DEVIN-014 (M02 Cycle 3, authorized by Brian): PR #28 verified
  merged (c67bddf); branch `m02/foundation-cycle3`. User/role admin
  APIs + signatory-grant admin APIs under scoped-U01 coverage;
  migration 0003 closes duplicate-global-grant hole (NULLS NOT
  DISTINCT); OpenAPI snapshot contract test; non-required backend
  pytest CI (G9); /drafts decision recommended (defer to M04,
  pending Brian). 62/64 tests pass. Awaiting PR review.

- DEVIN-015 (M02 Cycle 4, authorized by Brian + Project/labels
  addenda): PR #29 verified merged (98866b4); branch
  `m02/foundation-cycle4`. Multi-scope role grants (migration
  0004, UNIQUE NULLS NOT DISTINCT); admin denial auditing
  (`*.denied` events); U04 own-draft scoped editing + PATCH
  /matrices/{id}; /me + /me/preferences; OpenAPI→TS type
  generation; pytest CI timeout/concurrency hardening (still
  non-required); closure-readiness matrix. 75/75 tests pass.
  Governance: labels Defect/document/MVP created + issues
  classified; milestone tracking issues #30–#33 filed for
  M03–M06; Project #4 statuses synced. Awaiting PR review.
  Addendum docs: 4 Mermaid architecture diagrams
  (docs/architecture/diagrams/, proposed/pending), persona review
  register (21 IDs reconciled, Cycle-4 column), CONTROL_LOG.md
  (append-only approvals; CTRL-001 /drafts corrected to PENDING).

- DEVIN-015 FINAL APPROVAL (Brian, 2026-12-31): Cycle 4
  implementation, architecture diagrams, persona register,
  control log, labels/governance, matrix-scoped live drafts for
  MVP, /drafts/{id} deferral to M04, and closure-readiness audit
  prep APPROVED (CONTROL_LOG CTRL-005; DECISION_LOG M02-IMPL-6).
  Mandatory change-logging + test-plan rules adopted (CTRL-006).
  PR #34 awaits Brian's manual merge. M02 NOT closed.

- DEVIN-016 (documentation/governance, authorized by Brian +
  PMBOK/Agile addendum): branch `docs/devin-016-prd-governance`.
  Published Governance PRD v1.0 (docx + GOVERNANCE_PRD.md
  companion, FR-01..09/NFR-01..04/AC-01..06); created
  PRODUCT_GOAL.md, DEFINITION_OF_DONE.md, SECURITY.md,
  CODEOWNERS (all PROPOSED pending Brian); authored
  AGILE_DOCUMENTATION_INVENTORY.md (12 categories,
  evidence-based) + PMI_AGILE_ALIGNMENT_MATRIX.md (10 domains,
  aligned-and-tailored, not certified); fixed ROADMAP drift
  (M01 Closed, M02 In Progress, ADR-005 resolved); registered
  R-20 (no LICENSE) + R-21 (doc drift); 21-persona simulated
  doc review 10 PASS / 11 CONDITIONAL / 0 FAIL; deferred-gap
  issues filed. Docs-only — no code changes. PR pending;
  awaiting Brian review. M02 remains open.

- DEVIN-016 ADDENDUM (persona expansion, same branch):
  PERSONA_COVERAGE_GAP_ANALYSIS.md authored — X01 Agile Coach
  MERGE→P04, X02 Privacy/Data Lifecycle ADD-provisional
  (panel→22 pending Brian), X03 Release/SRE DEFER to platform
  decision, X04 Migration Practitioner MERGE→P05. Real-world
  a11y UAT participant noted for M04/M07. Panel remains 21;
  all historical verdicts preserved. Issue filed for Brian's
  expansion decision.

- DEVIN-016 FINAL: PR #44 MERGED by Brian (0558c9d,
  2026-12-31T05:47:22Z). Governance PRD v1.0 + documentation
  baseline now on main.

- DEVIN-017 (post-merge governance/persona/M02-readiness,
  authorized by Brian's handoff bundle): branch
  `docs/devin-017-persona-m02-readiness`. Recorded approvals:
  governance baseline (CTRL-011), X02 activated as 22nd persona
  / X01→P04 / X04→P05 / X03 deferred (CTRL-012), milestone-
  gated flow + finance N/A (CTRL-012), PRODUCT_GOAL structure
  (metrics OPEN). Delivered PERSONA_COVERAGE_MATRIX
  xlsx+parity-tested MD companion, X02 definition in
  SME_PERSONAS, register v0.4 (22 active), DEVIN_INSTRUCTIONS
  v1.1 permanent preamble + post-execution template, M02
  closure-readiness audit → CONDITIONAL GO (blockers = Brian
  decisions only). Docs-only. PR pending; M02 NOT closed.

- DEVIN-017 FINAL: PR #46 MERGED by Brian (4edd29c,
  2026-12-31T16:51:25Z). 22-persona panel + governance
  baseline now on main.

- DEVIN-018 (M02 governance resolution, authorized post-merge):
  branch `docs/devin-018-m02-governance`. WP-A pytest CI audit
  (12/12 green) + promotion proposal (not applied); WP-B privacy/
  retention packet (Option A rec, durations OPEN); WP-C >90d
  grant approver packet (Option B rec, fail-closed preserved);
  WP-D decision ledger + retro template + metric candidates +
  M02 audit v0.2 CONDITIONAL GO + 22-persona review (9P/13C).
  All decisions remain Brian's (D-01..D-16). Docs-only. PR
  pending; M02 NOT closed.

- DEVIN-018 FINAL: PR #48 MERGED by Brian (c431da6,
  2026-12-31T16:58:36Z).

- DEVIN-019 (M02 final governance/docs, authorized post-merge):
  branch `docs/devin-019-m02-final-governance`. Recorded Brian's
  approvals: D-02 retention Option A direction, D-03 roster
  Option B direction, D-04 pytest promotion APPROVED (token 404
  — Brian must apply; steps supplied; effective state verified
  unchanged), D-15 M02 closure DEFERRED. Delivered 30-issue
  coverage matrix, audit v0.3 (8P/8C/1B/1D), 22-persona review
  (9P/13C). Docs-only. PR pending; M02 open per Brian's deferral.

- DEVIN-019 FINAL: PR #49 MERGED by Brian (b25eae4,
  2026-12-31T17:05:40Z).

- DEVIN-020 (M02 final acceptance + all-issue review):
  branch `docs/devin-020-m02-acceptance`. All 30 open issues
  evaluated; closure recommendations published; #35/#43/#45/#22
  → Project #4 Brian Review (awaiting Brian; NOT closed);
  M02 acceptance packet delivered (CONDITIONAL GO; closure
  deferred); D-04 still approved-not-applied (Brian action).
  Docs-only. PR pending.

- DEVIN-020 FINAL: PR #50 MERGED by Brian (e7266a9,
  2026-12-31T17:27:46Z); issues #22/#35/#43/#45 CLOSED by
  Brian (verified).

- DEVIN-021 FINAL: PR #54 MERGED by Brian (c80fe58,
  2026-12-31T17:44:49Z); all 16 dispositions + #47 split
  approved.

- **M02 CLOSED (2026-12-31):** Brian authorized via DEVIN-023.
  13 issues closed with evidence; milestone #2 closed
  (18/18); RETRO-001 recorded; M03 planning packet delivered
  (planning only).

- DEVIN-022 (ratification implementation): branch
  `docs/devin-022-ratification-implementation`. Applied all
  dispositions to doc headers; CLOSE recommendations for
  11 doc issues (#3,#10–#15,#18,#19,#23,#42) + #47 separately
  = 12 total candidates; packet v0.4 CONDITIONAL GO. Docs-only. PR pending.
  **UPDATE: D-04 VERIFIED APPLIED** — contexts=[validate,pytest]
  on main (Brian applied; #53 closure recommended).

- DEVIN-021 (M02 ratification + final acceptance): branch
  `docs/devin-021-m02-ratification`. Ratification packets for
  16 M02 doc issues; #47 residuals → #51/#52/#53; D-04 still
  not applied (BLOCKED gate, Brian action #53); acceptance
  packet v0.3 CONDITIONAL GO. Docs-only. PR pending.

- DEVIN-020 CORRECTIONS: authoritative inventory corrected to
  33 open issues (was misstated as 30); #23 added, #42
  classified KEEP OPEN, #22 → scope-limited CLOSE, #47 SPLIT.
  Tallies reconcile 4/1/12/16=33. Applied to PR #50; no closures.

- DEVIN-024 (M03 requirements/architecture/persona review):
  branch `docs/devin-024-m03-planning` from main @ da48b2b
  (PR #56 merged; M02 closed — verified). WP1: M03_REQUIREMENTS.md
  — 29 PROPOSED requirements, 8 areas, unique IDs, ACs/negatives/
  deps/risks/test-map/persona-owner per row. WP2:
  M03_ARCHITECTURE.md — module boundaries, canonical row model,
  import state machine, error taxonomy, security controls,
  Mermaid diagrams; ezodf license risk flagged (recommend odfpy).
  WP3: M03_TEST_MATRIX.md — ~120 PLANNED cases D1/D2/D3, fixture
  corpus plan; 0 M03 tests executed. WP4: 22-persona review —
  8 PASS / 14 CONDITIONAL / 0 FAIL. WP5: #4/#16/#17 comments +
  governance sync. Planning only — no implementation, no closures.
  PR pending.

- DEVIN-024 WP0 ADDENDUM: M02 post-closure reconciliation
  complete — docs/governance/M02_POST_CLOSURE_RECONCILIATION.md.
  40-issue inventory verified; all 18 M02 issues VC; 14 CF + 5 DP
  open items reconciled; carryforward register created; 3 cosmetic
  Project #4 flags reported to Brian (no mutations on closed
  items). M02 remains CLOSED. PR #57 → Brian Review.

- DEVIN-024 FINAL CORRECTIONS: license evidence corrected
  (ezodf MIT/unmaintained per ADR-006; odfpy dual GPL-2.0+/
  Apache-2.0, Apache-2.0 elected; openpyxl MIT); Brian's six M03
  directions recorded — B-01/B-03/B-04 APPROVED DIRECTION,
  B-02 CONDITIONAL (prefer odfpy), B-05 OPEN/BLOCKED FOR
  PRODUCTION (#51), B-06 PROPOSED ONLY. WP0 reconciliation
  intact (VC19/CF14/DP5). PR #57 updated; awaiting Brian merge.

- DEVIN-024 ADDENDUM (persona/roadmap): completed-vs-remaining
  matrix + full 22-persona M01–M07 review + disposition register
  + M03–M07 rebaseline on PR #57 (head pending). M02 baseline
  preserved (VC19/CF14/DP5). Awaiting Brian merge + decisions.

- DEVIN-025 (M03a impl): branch `feat/m03a-spreadsheet-foundation`
  from main @ 99b6d51. Spreadsheet foundation package + 21 tests
  + threat model + scope map. Docs+code, no schema/API.
  PR pending Brian review.

- DEVIN-025 ADDENDUM: social preview asset prepared
  (M03a-in-progress.png) — PREPARED NOT PUBLISHED; Brian uploads
  via repo Settings. Checklist gate added to milestone policy.
