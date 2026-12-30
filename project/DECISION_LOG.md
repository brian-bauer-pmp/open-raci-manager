# DECISION LOG — Open RACI Manager

Architectural and governance decisions. Superseded decisions are
retained, not deleted.

## ADR-001: Branch protection for `main`

- **Date:** 2026-12-30
- **Status:** Implemented and verified via GitHub API (2026-12-30)
- **Context:** Governance requires PR-only changes, no force pushes,
  no deletion of `main`, merge authority reserved for Brian.
- **Decision:** Configure GitHub branch protection / ruleset on
  `main` requiring pull requests and status checks, blocking force
  pushes and deletions. Devin never merges.
- **Enforced settings:** require PR + 1 approval (stale reviews
  dismissed), required status check `validate`, enforce admins,
  no force pushes, no deletions, conversation resolution required.
- **Limitation:** GitHub cannot distinguish Devin's token from
  Brian's; "Devin never merges" is enforced by policy and by the
  requirement that every merge has Brian's approval. If Brian's
  account approves, either identity could technically click merge.
- **Verification caveat:** the required check context `validate`
  must match the CI job name; verify after the first workflow run.

## ADR-002: Modular monolith architecture

- **Date:** 2026-12-30
- **Status:** Draft — pending Brian's approval
- **Context:** Governance requires modular monolith initially,
  documented boundaries, future scalability, AI readiness.
- **Decision:** Single deployable with bounded modules
  (`api`, `authz`, `raci-core`, `import`, `matching`, `ownership`,
  `audit`, `ai-gateway`) per `docs/architecture/ARCHITECTURE.md`.
- **Consequences:** Module interfaces must be documented; hot
  modules may be extracted later; AI integrates only via
  `ai-gateway`.

## ADR-003: Immutable published versions and audit records

- **Date:** 2026-12-30
- **Status:** Draft — pending Brian's approval
- **Context:** Governance rules 15–17 require immutable historical
  RACI records and sign-off for ownership transfers.
- **Decision:** `RaciVersion` and `AuditRecord` are append-only;
  corrections are new records; transfers require recorded sign-off.
- **Consequences:** No update/delete paths for these entities;
  data-retention policy needed (see RISK R-07).

## ADR-006: ODS library selection (PROPOSED)

- **Date:** 2026-12-30
- **Status:** Proposed — pending Brian's approval
- **Decision:** Recommend `odfpy` for ODS import/export; `ezodf`
  rejected (unmaintained since 2015, license ambiguity).
- **Blocking question:** odfpy is GPL-2.0 — Brian must rule on
  license acceptability or direct evaluation of `odfdo`.
- **Full analysis:** `docs/decisions/ADR-006-ods-library.md`

## ADR-005: Technology stack (PROPOSED)

- **Date:** 2026-12-30
- **Status:** Proposed — pending Brian's approval (issue #2)
- **Decision:** React+TypeScript frontend; Python+FastAPI backend;
  PostgreSQL; Docker dev environment; pytest+Playwright testing;
  GitHub Actions CI; openpyxl + ezodf for XLSX/ODS.
- **Full analysis:** `docs/decisions/ADR-005-technology-stack.md`
- **Open questions:** ODS export scope; org constraints.

## ADR-004: AI disabled by default with human authorization

- **Date:** 2026-12-30
- **Status:** Draft — pending Brian's approval
- **Context:** Governance architecture requirements on AI.
- **Decision:** AI behind feature flags (default off); recommendations
  require human authorization; AI cannot approve ownership changes
  or publish versions; server-side enforcement.
- **Consequences:** `ai-gateway` module; AI-safety test plan applies
  to any enablement PR.
