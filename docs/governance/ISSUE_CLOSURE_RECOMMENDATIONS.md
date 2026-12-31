# ISSUE CLOSURE RECOMMENDATIONS — Open RACI Manager
Version: 0.1 | Status: RECOMMENDATIONS ONLY — no issue closed |
Owner: Brian Bauer | Prepared by: Devin | Date: 2026-12-31
Baseline: `main` @ b25eae4 (PR #49 merged 2026-12-31T17:05:40Z)
Scope: all **33** open issues verified via `gh issue list`
(2026-12-31, re-verified after DEVIN-020 corrections —
actual count is 33, not 30; see Summary reconciliation) — titles/statuses quoted from GitHub, not inferred.
Per DEVIN-020 WP1: Brian approved a *review and recommendation*,
not closure. **Devin closes nothing; every CLOSE below requires
Brian's separate explicit closure instruction.**

Verdicts: CLOSE = all acceptance criteria demonstrably met by
merged evidence; KEEP OPEN = gap remains (named); SPLIT =
deliverable satisfied but downstream decisions must live
elsewhere; DEFER = correctly gated to future milestone/decision.

## Priority candidates (per DEVIN-020)

| Issue | Title | State | Acceptance (from issue) | Evidence | Recommendation | Brian approval reference |
|---|---|---|---|---|---|---|
| #35 | Governance PRD v1.0 + agile documentation baseline | Open / M02 | "All new governance artifacts are PROPOSED pending Brian's PR review" | PR #44 merged `0558c9d`; PRDs/artifacts live; GOV PRD v1.0, DoD v0.2, SECURITY v0.2 APPROVED via DEVIN-017 decision 1 (CTRL-011) | **CLOSE** — all criteria met; PROPOSED artifacts ratified | Brian's DEVIN-017 written decision 1 + PR merges #44/#46/#48/#49 |
| #43 | Persona panel expansion decision (X02) | Open / M02 | Dispositions for X01–X04; Brian approval required | GAP_ANALYSIS v0.2; X02 activated in SME_PERSONAS; matrix v0.2 + parity PASS; register v0.4+; CTRL-012 APPROVED | **CLOSE** — decision executed and documented | Brian's DEVIN-017 written decision 2 (CTRL-012) |
| #45 | DEVIN-017 persona expansion tracking | Open / M02 | Matrix, 22-persona register, parity tests, instructions update merged | PR #46 merged `4edd29c`; all artifacts live; parity checker PASS | **CLOSE** — deliverable complete and accepted | Brian merge of PR #46 |
| #42 | Retrospective / lessons-learned format | Open / M02 | Format decision (RETROSPECTIVES.md vs STATUS section); first entry at M02 closure | RETROSPECTIVE_TEMPLATE.md v0.1 **PROPOSED** — not ratified (D-10 OPEN); no retro entry yet | **KEEP OPEN** — gap: Brian format ratification (D-10) | n/a — pending Brian |
| #47 | DEVIN-018 governance review tracking | Open / M02 | Track WP-A–D delivery | PR #48 merged `c431da6` — all four WPs delivered; BUT D-04 promotion not yet applied (Brian action), D-02/D-03 specifics open | **SPLIT** — recommend CLOSE of tracking issue once Brian confirms deliverables accepted; downstream items already owned by DECISION_LEDGER D-02/D-03/D-04 + audit v0.3 + #33. Alternative: KEEP OPEN until D-04 applied. Brian chooses. | Brian merge of PR #48 + closure instruction |

## M02 milestone issues #3–#23, #4

Common finding: most M02 design docs remain **DRAFT/PROPOSED**
with "pending Brian's approval" headers, while implementation
proceeded under directional approvals (DEVIN-009/010/011).
Acceptance criteria require *approved* artifacts — so issues stay
OPEN pending Brian's ratification pass, not because work is
missing. Evidence column cites the governing doc.

| Issue | Title | State | Acceptance (verbatim/linked) | Evidence | Recommendation | Gap / approval needed |
|---|---|---|---|---|---|---|
| #3 | Finalize permission matrix | Open / M02 | "Approve the draft persona permission matrix in PERMISSIONS.md" | `docs/personas/PERMISSIONS.md` header: **STATUS: DRAFT — pending Brian's approval** | **KEEP OPEN** | Brian ratification of matrix (BL-04) |
| #4 | Define supported spreadsheet formats | Open / M02 | "Specify which spreadsheet formats (CSV/XLSX columns, templates) the importer must support" | `docs/architecture/SPREADSHEET_SPEC.md` PROPOSED — Q9 directionally approved; details pending; feeds #16/M03 | **DEFER** → M03 gate | Brian format detail confirmation + M03 authorization |
| #10 | M02-02 Modular monolith architecture | Open / M02 | "approved ARCHITECTURE.md with module interface contracts; ADR if boundaries change" | `docs/architecture/ARCHITECTURE.md` **STATUS: DRAFT — pending Brian's approval**; ADR-005 exists | **KEEP OPEN** | Brian approval of ARCHITECTURE.md/MODULES.md |
| #11 | M02-03 DB schema design | Open / M02 | "approved DATA_MODEL.md + DDL/migrations plan; integrity rules enforced" | `DATA_MODEL.md` DRAFT; `DATA_MODEL_M02.md` PROPOSED (Q2/Q3/Q5 directional); migrations 0001–0004 implemented + 75 tests | **KEEP OPEN** | Schema implemented & tested; needs Brian doc ratification |
| #12 | M02-04 AuthN/AuthZ model | Open / M02 | "approved permission model + auth mechanism; negative authz test plan" | `AUTHZ_MODEL.md` PROPOSED — Q1–Q3 directional; authz + denial-audit tests green; depends on #3 | **KEEP OPEN** | Ratification + #3 closure |
| #13 | M02-05 RACI entity relationships | Open / M02 | "documented ER model approved" | `DATA_MODEL_M02.md` PROPOSED; DATA_RELATIONSHIPS diagram verified vs code | **KEEP OPEN** | Brian approval of ER model |
| #14 | M02-06 Immutable versioning design | Open / M02 | "approved versioning design + integrity tests planned" | `OWNERSHIP_STATE_MACHINE.md` PROPOSED (D2+G1 approved); publish service + concurrency tests green | **KEEP OPEN** | Remaining doc details pending Brian |
| #15 | M02-07 Audit-event architecture | Open / M02 | "approved audit design" | DATA_MODEL_M02 audit_events implemented; audit+denial tests green; retention input = D-02 OPEN | **KEEP OPEN** | Audit design approval + D-02 durations |
| #16 | M02-08 Spreadsheet integration contracts | Open / M02 | "approved format spec + API contract draft" | `SPREADSHEET_SPEC.md` PROPOSED; `API_CONTRACTS.md` PROPOSED — "No endpoints implemented" (correct — M03) | **DEFER** → M03 | M03 authorization; format decision #4 |
| #17 | M02-09 Reconciliation interfaces | Open / M02 | "approved interface contracts" | `OWNERSHIP_STATE_MACHINE.md`/API_CONTRACTS design recorded; MatchSuggestion entities exist; build = M05 | **DEFER** → M05 | M05 authorization |
| #18 | M02-10 Ownership approval state machine | Open / M02 | "approved state machine + transition rules" | `OWNERSHIP_STATE_MACHINE.md` PROPOSED — D2+G1 approved, details pending; 0002 entities + guards tested | **KEEP OPEN** | State-machine detail ratification; M06 workflow |
| #19 | M02-11 Scalability and performance targets | Open / M02 | "approved targets + async job strategy for import/matching" | `SCALABILITY.md`/`SECURITY_SCALABILITY.md` PROPOSED; provisional targets APPROVED DEVIN-011 but "NOT demonstrated results"; thresholds OPEN (D-06) | **KEEP OPEN** | Measurable thresholds = D-06 Brian decision; overlaps #5 |
| #20 | M02-12 AI-ready extension interfaces | Open / M02 | "approved interface spec" | `AI_READINESS.md` **STATUS: DRAFT**; AI disabled by default; no AI surface built | **KEEP OPEN** (design draft exists; approval pending) or DEFER → M05/M07 | Brian approval of AI_READINESS.md |
| #21 | M02-13 Accessibility design architecture | Open / M02 | "approved a11y design notes + test plan mapping" | `UI_QUALITY_CHECKLIST.md` DRAFT (rubric authorized DEVIN-012); UI-01..17 defined; thresholds D-06 OPEN | **DEFER** → M04 gate | M04 authorization + D-06 thresholds |
| #22 | M02-14 Security requirements | Open / M02 | "approved SECURITY requirements section or doc" | `SECURITY.md` v0.2 **APPROVED** (DEVIN-017 decision 1) — satisfies AC for this scope; threat model is a *separate* issue (#37/M06), not part of #22's AC | **CLOSE (scope-limited)** — requirements baseline approved; residual threat-model work explicitly retained under #37/D-09 | Brian confirmation of scoped closure |
| #23 | M02-15 Automated architecture testing | Open / M02 | "approved test-architecture approach; tooling identified" | `TESTING_ARCHITECTURE.md` PROPOSED (Q10 directional; required-contexts pending = D-04); 75-test suite + OpenAPI snapshot + validators in CI; pytest promotion approved-not-applied | **KEEP OPEN** | D-04 application by Brian completes the "required checks" element |

## Later-milestone / governance issues — all DEFER (gates intact)

| Issue | Title | State | Recommendation | Gate |
|---|---|---|---|---|
| #5 | Define performance targets | Open / M07 | **DEFER** | D-06 thresholds + M07; overlaps #19 |
| #6 | Assign SME participants for UAT | Open / M07 | **DEFER** | UI exists M04+; real-human recruitment D-16 |
| #30 | M03 milestone tracking | Open / M03 | **DEFER** | M03 authorization |
| #31 | M04 milestone tracking | Open / M04 | **DEFER** | M04 authorization |
| #32 | M05 milestone tracking | Open / M05 | **DEFER** | M05 authorization |
| #33 | M06 milestone tracking | Open / M06 | **DEFER** | M06 authorization; carries D-02/D-03/D-09 |
| #36 | Select repository LICENSE | Open / M07 | **DEFER** (time-sensitive) | Brian legal decision D-01 — recommend earlier action; public repo unlicensed = all-rights-reserved (R-20) |
| #37 | Threat model | Open / M06 | **DEFER** | M06 or Brian's earlier pull (D-09) |
| #38 | CHANGELOG process | Open / M07 | **DEFER** | First tagged release / M07 |
| #39 | Backup/recovery runbook | Open / M07 | **DEFER** | Platform decision D-07 first |
| #40 | CODE_OF_CONDUCT | Open / none | **DEFER** | Post-MVP community decision D-11 |
| #41 | Public CONTRIBUTING.md | Open / M07 | **DEFER** | M07 / Brian format decision D-12 |

## Summary (corrected — DEVIN-020 final corrections)

Authoritative inventory: **33 open issues** (verified
`gh issue list --state open` → IDs 3,4,5,6,10–23,30–33,35–43,45,47;
re-verified 2026-12-31 — no state changes since first pass).

- **CLOSE candidates (4):** #22 (scope-limited — SECURITY.md v0.2
  APPROVED satisfies AC; threat model stays #37), #35, #43, #45 —
  all evidence merged and Brian-approved; closures await Brian's
  explicit instruction.
- **SPLIT candidates (1):** #47 — DEVIN-018 tracking deliverable
  complete (PR #48 merged); downstream policy specifics (D-02
  durations, D-03 roster, D-04 enforcement) remain OPEN under
  DECISION_LEDGER — do not falsely close the policy work.
- **KEEP OPEN (12):** #42 (D-10 retro format unratified), #3,
  #10–#15, #18, #19, #20, #23 — work delivered but governing
  docs still DRAFT/PROPOSED pending Brian ratification.
- **DEFER (16):** #4, #16, #17, #21 (M02 issues gated to
  M03/M04/M05) + #5, #6, #30–#33, #36–#41 — milestone/decision
  gates intact.

**Reconciliation: 4 + 1 + 12 + 16 = 33 = actual open count.**
Correction note: earlier revision said "30 issues" with
KEEP OPEN (13) and DEFER (12) — both wrong: actual open count
is 33, #42 was omitted from the disposition list, #23 was
missing from the acceptance-review table, and #22's
recommendation was SPLIT rather than scope-limited CLOSE.
Fixed per Brian's DEVIN-020 final corrections.

**No bulk-close performed. Project #4 statuses and ISSUE_LOG
already reflect verified open states; no changes made.**
