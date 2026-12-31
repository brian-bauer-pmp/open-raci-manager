# UI QUALITY CHECKLIST — Open RACI Manager

> **STATUS: DEFERRED — M04 gate (issue #21, Brian's DEVIN-022
> ratification).** Rubric authorized by Brian via DEVIN-012
> addendum (UI Quality Checklist and 21-Persona Review).
> Canonical home for UI-01…UI-17 acceptance criteria, milestone
> gates, and simulated persona reviews. Simulated reviews are
> **not** human approval or UAT (`UAT_PLAN.md`).

## Rubric and milestone gates

Verdicts: `PASS` (observable evidence required — design intention
is not enough), `CONDITIONAL` (tracked remediation or Brian-
approved deferral), `FAIL`, `NOT YET TESTABLE` (unbuilt interface —
never reported as PASS).

| ID | Quality dimension | Acceptance evidence / questions | Earliest gate |
|----|-------------------|----------------------------------|---------------|
| UI-01 | Visual hierarchy and polish | Consistent typography, spacing, alignment, density, color, icons, meaningful emphasis; no arbitrary styles | M04 |
| UI-02 | Design system | Semantic tokens, reusable components, documented states, light/dark/high-contrast support | M02 scaffold / M04 implementation |
| UI-03 | Navigation and discoverability | Primary tasks obvious; breadcrumbs/context, search, predictable actions, role-appropriate navigation | M04 |
| UI-04 | RACI grid usability | Large-matrix readability, sticky context, edit affordances, filtering/sorting/search, keyboard operation, clear A/R/C/I distinction without color alone | M04 |
| UI-05 | Workflow feedback | Loading, empty, error, retry, validation, success, conflict and permission-denied states useful and actionable | M04 |
| UI-06 | Ownership approval UX | Exact revision shown; signatory scope/expiration visible; primary/secondary and incoming-owner acceptance understandable; no accidental approval | M06 |
| UI-07 | Spreadsheet UX | Template download, import preview, validation errors, human-confirmed matching, line-by-line reconciliation, original-file evidence | M03–M05 |
| UI-08 | Responsive layouts | Desktop, tablet, mobile and zoom behavior documented and tested; no inaccessible horizontal traps | M04 |
| UI-09 | Accessibility | WCAG 2.2 AA testing, semantics, focus order/visibility, screen reader, keyboard, target size, non-drag alternative, reduced motion, contrast | M04/M07 |
| UI-10 | Themes and preferences | Light/dark/high contrast, font size, accessible color customization, persisted preferences | M04 |
| UI-11 | Interaction performance | Measured latency, responsive controls, stable layout, realistic RACI datasets, virtualization where justified | M04/M07 |
| UI-12 | Web Vitals | LCP, INP, CLS measured with declared browser, device, network, workload and method; thresholds separately approved | M07 |
| UI-13 | Cross-browser and visual regression | Screenshot baselines, supported browser/device matrix, visual diffs reviewed, no regressions | M04/M07 |
| UI-14 | Error prevention and recovery | Confirm destructive actions, unsaved changes, concurrency conflicts, retry and recovery without data loss | M04/M06 |
| UI-15 | Security and privacy UX | No leaked cross-tenant data, permission-aware affordances, sensitive data minimized, audit views authorized | M04/M06 |
| UI-16 | Usability evidence | Task scenarios by role, task completion, error rate, comprehension, qualitative feedback; actual user testing distinguished from simulations | M04/M07 |
| UI-17 | Consistency with APIs and requirements | UI labels, permission behavior, errors and workflows match API contracts, glossary and approved requirements | M04–M07 |

**Reference targets (not automatic approvals):** W3C WCAG 2.2
Level AA; Google's good Core Web Vitals — LCP ≤2.5 s, INP ≤200 ms,
CLS ≤0.1 — evaluated in appropriate field conditions.
Project-specific targets and test environments require Brian's
approval before becoming hard gates.

## Acceptance and approval rules

1. **M02 Cycle 1:** P12 and all 21 personas review the
   scaffold/design-system direction. Unbuilt UI behavior is
   `NOT YET TESTABLE`; no blanket UI PASS.
2. **M04 UI implementation:** all applicable UI-01–UI-17 criteria
   have executed tests or explicitly approved deferrals; no
   unresolved critical/high visual, accessibility, security or
   functional defects.
3. **M07 release:** actual usability, visual regression,
   accessibility, cross-browser and measured performance evidence;
   P08, P12, V04, V05 provide separate simulated assessments.
   Brian is final acceptance authority.
4. Any `FAIL` or unresolved critical/high issue blocks the
   applicable UI acceptance gate. `CONDITIONAL` requires a tracked
   remediation or Brian-approved deferral with risk.
5. Simulated unanimous PASS is not proof of actual user
   acceptance. Never claim approval by real experts or actual UAT
   without human evidence.

## Cycle-1 scaffold evidence (verified 2026-12-31, UTC)

Source: `frontend/` on `m02/foundation-cycle1` (commit `7ca2657`+).

| Check | Evidence | Verdict |
|-------|----------|---------|
| Semantic HTML | `src/App.tsx`: `<main>`, `<section aria-labelledby>`, `<h1>/<h2>` hierarchy, `role="alert"` on error | PASS (structure) |
| Focus visibility | `src/styles/app.css`: `:focus-visible` outline using `--color-focus` token | PASS (mechanism present; visibility unverified visually) |
| Design tokens | `src/styles/tokens.css`: semantic color/space/radius/font vars; light + dark + `prefers-contrast: more` + `forced-colors` + `prefers-reduced-motion` (added C2) | CONDITIONAL — tokens exist; contrast ratios UNMEASURED |
| Loading/empty/error states | `App.tsx`: "checking…", "No matrices visible…", error `role="alert"` | CONDITIONAL — minimal states only; retry/validation/conflict states absent (M04) |
| Build | `tsc --noEmit` + `vite build` via `node:20-alpine` — PASS | PASS |
| Responsive behavior | No breakpoints/media queries beyond color scheme | **NOT YET TESTABLE** (M04) |
| Contrast (WCAG AA) | Not measured — no tooling run | **NOT YET TESTABLE** (M04) |
| Web Vitals LCP/INP/CLS | Not measured | **NOT YET TESTABLE** (M07) |
| Keyboard/touch interaction | No interactive widgets beyond links/list yet | **NOT YET TESTABLE** (M04) |
| Visual regression / cross-browser | No baselines, no matrix | **NOT YET TESTABLE** (M04/M07) |

## Test-cleanup privilege-bypass review (addendum §Special concern)

**What exists:** `backend/tests/conftest.py` `seed` fixture deletes
test rows as `raci_owner` with `SET session_replication_role =
'replica'` for that session only, because immutability triggers
(correctly) block `raci_app` DELETEs.

**Isolation evidence (executed 2026-12-31, UTC; strengthened same
day per Brian's final corrections):**

Guard = `backend/tests/conftest.py::_assert_disposable_owner_db`,
required BEFORE any connection. All three conditions must hold:

1. **Explicit marker:** env `RACI_DISPOSABLE_TEST_DB=1` (exact
   string `"1"` — `"true"` refused; negative-tested).
2. **Local host only:** localhost / 127.0.0.1 / ::1.
3. **Disposable name:** database name contains `test` or `dev`.

| Check | Result |
|-------|--------|
| `raci_app` attempts `SET session_replication_role='replica'` | **DENIED** — `ProgrammingError`; also enforced as automated test `test_app_role_cannot_bypass_immutability` (26-test suite) |
| `raci_owner` same statement | Allowed — docker dev container superuser only |
| Application code path | No app code issues this SET; only `tests/conftest.py` |
| Production workflows | `session_replication_role` requires superuser; production `raci_app` credential cannot invoke it; migrations contain no trigger-disabling statements |
| Missing marker | **REFUSED** — RuntimeError before connect (negative tests `test_refused_without_marker`, `test_marker_must_equal_1`) |
| Remote host + marker | **REFUSED** — `test_refused_remote_host_even_with_marker` |
| Non-disposable name + marker | **REFUSED** — `test_refused_non_disposable_name_even_with_marker` |
| Immutability triggers | **Not weakened** — triggers and revokes unchanged |

**Residual risk:** the bypass exists at all in the test harness —
mitigated by (a) app-role denial proof + automated test, (b)
triple guard (marker + local host + disposable name), (c) tests
gated behind `RUN_DB_TESTS=1`, (d) owner URL separate env var.
Recorded as R-17 (MITIGATED). Safer long-term alternative for
M06+: per-test schema/database provisioning — deferred.

## M02 Cycle-1 simulated review — 21 personas

Reviewer type for every row: **SIMULATED** (Devin applying persona
criteria). Scope: frontend scaffold + design-system direction +
Cycle-1 foundation deliverables. Evidence refs: `frontend/`,
`backend/tests/`, TEST_EVIDENCE.md DEVIN-012 sections.

| Persona | UI IDs reviewed | Verdict | Evidence | Top concern | Severity | Remediation | Milestone |
|---------|-----------------|---------|----------|-------------|----------|-------------|-----------|
| U01 Administrator | UI-02, UI-05, UI-15 | CONDITIONAL | Scaffold has no admin surfaces; API enforces U01 server-side (tested 403) | No UI affordance model for admin actions yet | Medium | Define permission-aware affordances in M04 | M04 |
| U02 Executive | UI-03, UI-16 | NOT YET TESTABLE | No executive views exist | Read-only summary UX undesigned | Medium | M04 dashboards/read-only views | M04 |
| U03 Reader | UI-03, UI-04, UI-09 | NOT YET TESTABLE | Cross-tenant denial proven at API (404, no leak) | Readable published-RACI presentation unbuilt | Medium | M04 reader UX + a11y pass | M04 |
| U04 Contributor | UI-04, UI-05, UI-14 | NOT YET TESTABLE | Draft-edit API exists; no UI | Draft editing + signatory UX unspecified | High | M04 grid editing + M06 signatory UX (UI-06) | M04/M06 |
| P01 Principal TPM | UI-17 | CONDITIONAL | API contracts doc exists; UI labels not yet mapped | UI↔glossary/contract consistency unverified | Low | Traceability pass at M04 | M04 |
| P02 Senior Program Manager | UI-03, UI-16 | CONDITIONAL | Milestone docs honest about scaffold-only state | Task-flow usability unevidenced | Medium | Task-based usability sessions M04/M07 | M04/M07 |
| P03 Engineering Manager | UI-02, UI-11 | CONDITIONAL | Token architecture + typed client are maintainable; component layer absent | No component library boundaries yet | Medium | Component architecture proposal at M04 planning | M04 |
| P04 PMO/Governance Director | UI-06, UI-15 | NOT YET TESTABLE | Audit API events exist; no audit UI | Approval/audit presentation undesigned | Medium | M06 audit UX per UI-06/UI-15 | M06 |
| P05 Data Migration Architect | UI-07 | NOT YET TESTABLE | No import UI (correctly — M03+) | Import preview/reconciliation UX undefined | Medium | M03–M05 per UI-07 | M03–M05 |
| P06 Business Systems Analyst | UI-05, UI-17 | CONDITIONAL | problem+json error shape consistent; no forms yet | Field labels/rules UX unspecified | Low | M04 form/validation spec | M04 |
| P07 Security Architect | UI-15 | CONDITIONAL | API-level cross-tenant/forged-claim tests pass; UI permission-awareness unbuilt | Risk of client-side-only affordance leakage later | Medium | Server-side enforcement stays authoritative; UI-15 tests M04 | M04 |
| P08 UX/Accessibility Architect | UI-09, UI-10 | CONDITIONAL | Semantic HTML + focus-visible mechanism + dark tokens present; contrast UNMEASURED | WCAG AA conformance unproven | High | axe + manual AT testing M04; contrast audit first | M04 |
| P09 AI Orchestration Architect | UI-17 | CONDITIONAL | No AI UI; AI disabled by default preserved | Future AI suggestion labeling must be unmistakable | Low | AI-01…07 + UI labeling rules at M05 | M05 |
| P10 DevSecOps Architect | UI-13 | CONDITIONAL | Build reproducible via lockfile + containerized Node; no visual/E2E CI yet | Visual regression infra absent | Medium | Add screenshot/E2E jobs per progressive gates (G9) | M04+ |
| P11 Open-Source Maintainer | UI-02 | CONDITIONAL | Pinned deps, lockfile committed, permissive licenses | Design-system dependency choices unmade | Low | Token/component lib ADR at M04 | M04 |
| **P12 Principal Frontend Experience & Interaction Architect** | **UI-01…UI-05, UI-08, UI-10, UI-11, UI-13, UI-16 (lead)** | **CONDITIONAL** | Tokens, semantics, focus ring, states skeleton verified; build PASS; contrast/responsive/Web-Vitals UNMEASURED | No visual polish evidence possible at scaffold stage; thresholds OPEN | Medium | Execute defined gates M04/M07; propose numeric UI thresholds for Brian approval | M02/M04/M07 |
| V01 TPM Governance Auditor | UI-17 | PASS | This document + ledgers record honest verdicts; no invented approvals | — | — | — | — |
| V02 Data Integrity Architect | UI-14 | CONDITIONAL | Immutable history enforced server-side (tested); conflict UX unbuilt | Stale-write UX (409) not surfaced yet | Medium | M04 conflict-state design per UI-05/UI-14 | M04 |
| V03 Security Auditor | UI-15 | CONDITIONAL | Negative authz tested at API; UI-level denial UX absent | Permission-denied states undefined | Medium | UI-15 negative UI tests M04 | M04 |
| V04 Accessibility/UX Auditor | UI-09 | CONDITIONAL | A11y obligations preserved; no AT testing possible yet | Independent a11y audit owed at M04 | High | Coordinate with P08; axe + AT sessions M04 | M04 |
| V05 Release Assurance Director | UI-16 | CONDITIONAL | Evidence complete for Cycle-1 scope; release gates defined | Release-blocking criteria need Brian-approved thresholds | Medium | Threshold approval + M07 evidence plan | M07 |

**Tally:** PASS 1 (V01) · CONDITIONAL 15 · NOT YET TESTABLE 5 ·
FAIL 0. No blanket UI PASS claimed; all UI-01…17 items without
executed evidence are marked NOT YET TESTABLE or CONDITIONAL with
named milestones.

**Reconciliation (verified 2026-12-31, UTC — DEVIN-012 final
corrections):** the table contains exactly **21 data rows — one
per persona, each with exactly one verdict** — and the tally
matches: PASS = {V01}; CONDITIONAL = {U01, P01, P02, P03, P06,
P07, P08, P09, P10, P11, P12, V02, V03, V04, V05} (15);
NOT YET TESTABLE = {U02, U03, U04, P04, P05} (5); FAIL = {} (0).
1 + 15 + 5 + 0 = 21. ✓

## M02 Cycle-2 simulated review — 21 personas (backend/foundation scope)

Cycle-2 scope is backend/schema/API foundation — no new UI. This
matrix assesses each persona against Cycle-2 deliverables only;
UI-dependent obligations remain governed by the Cycle-1 matrix
above and are NOT re-scored here. Reviewer type: **SIMULATED — not
UAT**.

| Persona | Focus | Verdict | Evidence | Residual concern | Severity | Remediation | Milestone |
|---|---|---|---|---|---|---|---|
| U01 Administrator | Authz scope, audit view | PASS | Global-scoped role+signatory grants tested; audit full view + 403 paths pass | — | — | — | — |
| U02 Executive | Audit summary view | PASS | U02 summary endpoint implemented; actor identity withheld — tested | Published-only dashboard UX still absent | Medium | M04 read-only views | M04 |
| U03 Reader | Cross-tenant denial | PASS | 404-no-leak retested post-Cycle-2 | — | — | — | — |
| U04 Contributor | Signatory grant model | CONDITIONAL | Ancestor-scope grant coverage + expiry/revocation tested; self-grant CHECK at DB | Draft-edit + signatory UX workflow not built | High | M04/M06 per UI-06 | M04/M06 |
| P01 Principal TPM | Governance/docs | PASS | Ledger, traceability, decision log synced for Cycle 2 | — | — | — | — |
| P02 Senior PM | Roadmap honesty | PASS | Cycle-2 scope/status recorded accurately | — | — | — | — |
| P03 Engineering Manager | Schema/migrations | PASS | 0002 up/down/up verified; constraints at DB boundary | — | — | — | — |
| P04 PMO/Governance Director | Approval entities | CONDITIONAL | approval_policies/requests/signatures exist with constraints | Quorum-resolution service not built | Medium | M06 transfer workflow | M06 |
| P05 Data Migration Architect | Import readiness | CONDITIONAL | Schema stable; import correctly absent | — | — | M03–M05 | M03–M05 |
| P06 Business Systems Analyst | Error contract | CONDITIONAL | problem+json + request_id consistent; pagination bounds validated | Form-level UX absent | Low | M04 | M04 |
| P07 Security Architect | Authz/DB guards | PASS | Self-grant CHECK, composite FK, triple-guard cleanup, fail-closed auth, least-privilege roles | pytest not yet a CI job (per G9) | Medium | CI job ≥M03 | M03 |
| P08 UX/Accessibility Architect | A11y tokens | CONDITIONAL | reduced-motion/contrast/forced-colors tokens added; contrast still UNMEASURED | WCAG AA unproven | High | axe + manual AT M04 | M04 |
| P09 AI Orchestration Architect | AI boundary | PASS | No AI surface; disabled-by-default preserved | — | — | — | — |
| P10 DevSecOps Architect | CI/ops | CONDITIONAL | `validate` CI PASS on PR #28; compose dev env stable | Backend pytest not in CI (G9 deferral) | Medium | Add job ≥M03 | M03 |
| P11 OSS Maintainer | Deps/licenses | PASS | Pinned deps, lockfile committed | — | — | — | — |
| P12 Frontend Experience Architect | Design tokens | CONDITIONAL | Token foundations extended; build PASS; measurable gates still M04/M07 | UI quality unmeasurable at scaffold stage | Medium | Defined gates M04/M07 | M04/M07 |
| V01 TPM Governance Auditor | Evidence honesty | PASS | TEST_EVIDENCE records actual commands/results; no invented passes | — | — | — | — |
| V02 Data Integrity Architect | DB enforcement | PASS | Composite FK, insert-only signatures, status-only guard, CHECK constraints — all direct-DB tested | routed_at freeze limitation documented for M06 | Low | Guard revision under change control | M06 |
| V03 Security Auditor | Negative coverage | PASS | 401/403/404/409/422 + constraint violations executed | — | — | — | — |
| V04 Accessibility/UX Auditor | A11y obligations | CONDITIONAL | Obligations preserved; no AT testing possible yet | Independent a11y audit owed M04 | High | Coordinate P08; axe+AT M04 | M04 |
| V05 Release Assurance Director | Release gates | CONDITIONAL | Cycle-2 evidence complete; thresholds still OPEN | Brian-approved UI thresholds pending | Medium | Threshold approval + M07 plan | M07 |

**Tally:** PASS 12 {U01, U02, U03, P01, P02, P03, P07, P09, P11,
V01, V02, V03} · CONDITIONAL 9 {U04, P04, P05, P06, P08, P10, P12,
V04, V05} · NOT YET TESTABLE 0 · FAIL 0. 12 + 9 = 21 ✓
Each persona appears exactly once. (Correction note: an earlier
narrative summary reported "10 PASS / 11 CONDITIONAL" — the
authoritative table above is the reconciled record; the Cycle-1
matrix above remains unchanged at 1/15/5.)

## M02 Cycle-3 simulated review — 21 personas (admin/API scope)

Cycle-3 scope: user/role + signatory-grant admin APIs, grant
uniqueness migration, OpenAPI contract test, non-required CI,
token fix. No new UI. Reviewer type: **SIMULATED — not UAT**.
UI-dependent obligations remain governed by the Cycle-1 matrix.

| Persona | Focus | Verdict | Evidence | Residual concern | Severity | Remediation | Milestone |
|---|---|---|---|---|---|---|---|
| U01 Administrator | Admin APIs | PASS | users/roles + signatory-grant endpoints implemented; scoped coverage, self-grant/self-renewal denial, 90-day cap, audit events — 16 tests | — | — | — | — |
| U02 Executive | Audit/denial | PASS | U02 audit summary retained; admin endpoints correctly 403 | — | — | — | — |
| U03 Reader | Denial coverage | PASS | 403 on all admin endpoints tested | — | — | — | — |
| U04 Contributor | Role/grant model | CONDITIONAL | U04 role grantable via API; no draft-edit workflow | Draft-edit + signatory UX unspecified | High | M04/M06 | M04/M06 |
| P01 Principal TPM | Governance | PASS | Ledger/traceability/decision log synced | — | — | — | — |
| P02 Senior PM | Status honesty | PASS | Cycle-3 scope/status accurate | — | — | — | — |
| P03 Engineering Manager | Schema/API quality | PASS | 0003 verified up/down/up + full chain; scope module clean; ApiError separation | user_roles single-scope limitation documented | Low | Schema change under control if needed | M04+ |
| P04 PMO/Governance Director | Approval entities | CONDITIONAL | Quorum policy data model unchanged; >90d grants fail CLOSED | Approver roster OPEN; quorum service M06 | Medium | M06 | M06 |
| P05 Data Migration Architect | Import readiness | CONDITIONAL | Unchanged; M03 scope | — | — | M03–M05 | M03–M05 |
| P06 Business Systems Analyst | Error contract | CONDITIONAL | problem+json consistent on new endpoints; request_id present | Form UX absent | Low | M04 | M04 |
| P07 Security Architect | Authz/DB guards | PASS | Scoped-U01 coverage (no escalation), self-grant CHECK + API denial, NULLS NOT DISTINCT fix, fail-closed >90d, least-privilege intact | Denial auditing on admin endpoints not yet implemented | Medium | Add denial audit events | M04+ |
| P08 UX/Accessibility Architect | A11y tokens | CONDITIONAL | Dark-scheme high-contrast override fixed (was applying light values on dark bg) | WCAG AA still UNMEASURED | High | axe + manual AT M04 | M04 |
| P09 AI Orchestration Architect | AI boundary | PASS | No AI surface; disabled-by-default preserved | — | — | — | — |
| P10 DevSecOps Architect | CI/ops | PASS | Non-required backend-tests.yml added per G9 (disposable PG, synthetic data, contents:read); validate still sole required check | Workflow unproven until first CI run on PR | Medium | Verify run on Cycle-3 PR; keep non-required | M02 |
| P11 OSS Maintainer | Deps/licenses | PASS | No new deps; pinned requirements unchanged | — | — | — | — |
| P12 Frontend Experience Architect | Token foundations | CONDITIONAL | Dark high-contrast fix; build PASS; measurable gates still M04/M07 | UI quality unmeasurable at scaffold stage | Medium | Defined gates M04/M07 | M04/M07 |
| V01 TPM Governance Auditor | Evidence honesty | PASS | TEST_EVIDENCE records actual commands/counts; bug found+fixed honestly reported | — | — | — | — |
| V02 Data Integrity Architect | DB enforcement | PASS | Grant uniqueness NULL hole found+fixed+proven; concurrency/immutability suites preserved (64 tests) | — | — | — | — |
| V03 Security Auditor | Negative coverage | PASS | Extensive new negatives: escalation 403s, self-grant/self-renew 403, cap 422, dup 409, forged headers, cross-scope 403/404 | — | — | — | — |
| V04 Accessibility/UX Auditor | A11y obligations | CONDITIONAL | Obligations preserved; token fix reviewed | Independent a11y audit owed M04 | High | Coordinate P08; axe+AT M04 | M04 |
| V05 Release Assurance Director | Release gates | CONDITIONAL | Cycle-3 evidence complete; thresholds still OPEN | Brian-approved UI thresholds pending | Medium | Threshold approval + M07 plan | M07 |

**Tally:** PASS 13 {U01, U02, U03, P01, P02, P03, P07, P09, P10,
P11, V01, V02, V03} · CONDITIONAL 8 {U04, P04, P05, P06, P08, P12,
V04, V05} · NOT YET TESTABLE 0 · FAIL 0. 13 + 8 = 21 ✓
Each persona appears exactly once.

## M02 Cycle-4 simulated review (DEVIN-015, 2026-12-31)

SIMULATED persona review — backend/API scope only; no UAT claims.
Cycle-4 deltas: multi-scope role grants (0004), admin denial
auditing, U04 own-draft scoped editing + PATCH /matrices/{id},
/me + /me/preferences, OpenAPI→TS types, CI reliability eval,
governance/label/project reconciliation.

| Persona | Focus | Verdict | Evidence | Residual gap | Severity | Mitigation | Milestone |
|---------|-------|---------|----------|--------------|----------|------------|-----------|
| U01 Admin | Admin paths + audit | PASS | Denial auditing added; 75 tests | — | — | — | — |
| U02 Executive | Audit summary | PASS | Unchanged; prefs endpoint added | — | — | — | — |
| U03 Reader | Cross-tenant isolation | PASS | No-leak 404s preserved under new edit paths | — | — | — | — |
| U04 Contributor | Draft-edit authz | CONDITIONAL | Own-draft+scope+draft-status enforced; publish 403 (NA-02); 4 tests | Draft-edit UX/workflow still absent (M04) | Medium | M04 UI | M04 |
| P01 Product Owner | Governance/scope | PASS | Cycle-4 scope honored; no unauthorized work | — | — | — | — |
| P02 Enterprise Architect | Architecture integrity | PASS | 0004 schema change clean; module boundaries held | — | — | — | — |
| P03 Engineering Manager | Schema/API quality | PASS | 0004 verified up/down/up; scope module unchanged; ApiError separation kept | — | Low | Schema change under control | M04+ |
| P04 PMO | Approval entities | CONDITIONAL | Unchanged | Approver roster OPEN; quorum M06 | Medium | M06 | M06 |
| P05 Data Migration | Import readiness | CONDITIONAL | Unchanged | — | — | M03–M05 | M03–M05 |
| P06 Business Analyst | Error contract | CONDITIONAL | problem+json + request_id consistent; *.denied events | Form UX absent | Low | M04 | M04 |
| P07 Security Architect | Authz/DB guards | PASS | Denial-audit gap CLOSED; multi-scope grants can't widen (scope checks unchanged); half-scope CHECK | — | — | — | — |
| P08 UX/A11y | Tokens | CONDITIONAL | Unchanged | WCAG AA unmeasured | High | axe+AT M04 | M04 |
| P09 AI Architect | AI boundary | PASS | No AI surface | — | — | — | — |
| P10 DevSecOps | CI/ops | PASS | pytest CI reliability evaluated (4/4 green); timeout+concurrency hardening; still non-required per G9 | Required-promotion decision ≥M03 | Medium | Brian approval M03 | M03 |
| P11 OSS Maintainer | Deps | PASS | No new runtime deps; generator is stdlib-only | — | — | — | — |
| P12 Frontend Architect | Token/type foundations | CONDITIONAL | openapi-types.ts generated + tsc PASS | Measurable UI gates M04/M07 | Medium | M04/M07 | M04/M07 |
| V01 TPM Auditor | Evidence honesty | PASS | Actual commands/counts; migration syntax iteration recorded honestly | — | — | — | — |
| V02 Data Integrity | DB enforcement | PASS | 0004 NULLS NOT DISTINCT + CHECK proven; 75 tests | — | — | — | — |
| V03 Security Auditor | Negative coverage | PASS | New negatives: multi-scope dup, half-scope, U04 others'-draft/out-of-scope/locked/publish, denial audit | — | — | — | — |
| V04 A11y/UX Auditor | A11y | CONDITIONAL | Unchanged | Independent audit owed M04 | High | M04 | M04 |
| V05 Release Assurance | Gates | CONDITIONAL | Cycle-4 evidence complete | UI thresholds OPEN | Medium | Brian thresholds + M07 | M07 |

**Tally:** PASS 13 {U01, U02, U03, P01, P02, P03, P07, P09, P10,
P11, V01, V02, V03} · CONDITIONAL 8 {U04, P04, P05, P06, P08, P12,
V04, V05} · NOT YET TESTABLE 0 · FAIL 0. 13 + 8 = 21 ✓
Each persona appears exactly once. U04 stays CONDITIONAL — draft-edit
*authorization* is implemented and tested, but the contributor UX
workflow remains M04 scope; no inflation claimed.
