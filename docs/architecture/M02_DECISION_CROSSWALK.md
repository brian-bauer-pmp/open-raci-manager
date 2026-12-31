# M02 DECISION CROSSWALK — Q1–Q10 (DEVIN-009)

> **STATUS: APPROVED (directional) — Brian, 2026-12-30 via DEVIN-009.**
> Records Brian's approved *meanings* for Q1–Q10. The A/B/C letters
> come from the Copilot decision review and do **not** correspond to
> lettered options in M02_PLANNING_LEDGER.md (which listed open
> questions only). Mapping below is by meaning. Directional choices
> are approved; **numeric values, retention periods, production
> platform, and quorum defaults remain OPEN pending separate
> approval.**

## Crosswalk

| ID | Ledger wording (original) | Approved choice | Approved meaning | Option match | Affected docs | Open subdecisions |
|----|---------------------------|-----------------|------------------|--------------|---------------|-------------------|
| Q1 | OIDC vs local-accounts auth | **C** | OIDC/SSO primary; isolated local dev accounts only | n/a — ledger had no options | AUTHZ_MODEL.md | IdP selection; local-account env flag; session policy details |
| Q2 | Org/project scoping depth | **C** | Organization, project AND individual RACI scope | n/a | DATA_MODEL_M02.md, AUTHZ_MODEL.md | Inheritance/override rules; tenant isolation tests |
| Q3 | Signatory grant delegation rules | **C** | Explicit scoped, time-limited, audited delegation | n/a | DATA_MODEL_M02.md, AUTHZ_MODEL.md, OWNERSHIP_STATE_MACHINE.md | Grantor eligibility; max duration; renewal |
| Q4 | Secondary-signatory quorum default | **C** | Configurable approval quorum w/ documented default; **incoming accountable-owner acceptance mandatory**; numeric default needs separate approval | Partial — ledger scoped to secondary signatories; approved meaning is broader (full quorum + owner acceptance). **Discrepancy flagged.** | OWNERSHIP_STATE_MACHINE.md, DATA_MODEL_M02.md | Numeric quorum default; owner-acceptance step mechanics |
| Q5 | Retention periods / legal hold (R-07) | **C** | Configurable retention classes; durations require policy approval | n/a | AUDIT_RETENTION.md, DATA_MODEL_M02.md | All durations; purge-authorizer roster; hash-chain vs manifest |
| Q6 | Performance targets (issue #5) | **B** | Provisional measurable MVP targets; numbers need separate approval | n/a | SECURITY_SCALABILITY.md, TESTING_ARCHITECTURE.md | Brian must approve/adjust each number; k6/locust harness |
| Q7 | Deployment platform | **B** | Docker local dev; deployment-neutral design; production platform OPEN | n/a | SECURITY_SCALABILITY.md, MODULES.md | Production hosting decision deferred to M07 |
| Q8 | Encryption-at-rest level | **C** | Encryption in transit AND at rest, managed keys/secrets | n/a | SECURITY_SCALABILITY.md, AUDIT_RETENTION.md | Key management choice; backup encryption verification |
| Q9 | CSV exclusion confirmation | **A** | CSV excluded from MVP; XLSX/ODS only | Direct match — ledger already stated exclusion | SPREADSHEET_SPEC.md | None (confirmed); M03 round-trip still required |
| Q10 | Additional required CI checks | **C** | Progressive CI: unit, integration, security, quality gates by milestone | n/a | TESTING_ARCHITECTURE.md, .github/workflows | Which checks become *required* protection contexts (needs Brian) |

## Discrepancies flagged

1. **Q4 scope broadened:** ledger asked only about secondary-signatory
   quorum; Brian's approved meaning covers the whole approval quorum
   AND adds mandatory incoming accountable-owner acceptance. Treated
   as approved; original narrower wording superseded — documented
   here per DEVIN-009 instruction.
2. **Letters vs options:** ledger defined no A/B/C options, so letter
   matching is impossible; all mappings are semantic. Recorded for
   audit honesty.
3. **Q9:** ledger phrased it as a confirmation question; approved
   answer confirms exclusion — consistent, no conflict.

## D1–D5 corrections (DEVIN-010 — Brian approved 2026-12-30)

| ID | Approved requirement | Implemented in | Status |
|----|---------------------|----------------|--------|
| D1 | Exactly one Accountable per row AND published version; snapshots coexist | DATA_MODEL_M02 (`raci_version_rows`/`raci_version_assignments` + `one_accountable_v` index, atomic publish tx); test specs §DEVIN-010 | Documented |
| D2 | Mandatory owner acceptance; configurable additional approvals; exact-revision signature binding; no invented quorum | OWNERSHIP_STATE_MACHINE, DATA_MODEL_M02 (`approval_policies`, `approval_requests` per-revision, `signatures.revision`); NA-16/17 | Documented; numeric default OPEN |
| D3 | Delegation max 90 days default; renewal only via authorized recorded action | AUTHZ_MODEL delegation section; `signatory_grants.valid_until/renewal_count`; NA-15 | Documented; exception policy proposed-open |
| D4 | Provider-neutral OIDC/SSO + provider-neutral managed keys; dev-only local accounts | AUTHZ_MODEL (`IdentityProvider` iface); SECURITY_SCALABILITY (`KeyManagement` iface); NA-10 | Documented; vendors open |
| D5 | Independent-approval deletion; append-only audit + integrity verification | AUDIT_RETENTION (purge workflow, hash-chain vs manifest OPEN) | Documented; durations OPEN |

## P1–P7/RPO/RTO and G1–G9 (DEVIN-011 — Brian approved 2026-12-30)

**Performance — approved PROVISIONAL planning targets** (not
demonstrated results; subject to M07 benchmarking):

| ID | Target | Status |
|----|--------|--------|
| P1 | Read matrix p95 < 500 ms (≤5k activities, k6×10k) | APPROVED provisional |
| P2 | Save draft p95 < 300 ms (single-row PATCH) | APPROVED provisional |
| P3 | Publish ≤5k activities < 5 s | APPROVED provisional |
| P4 | Import 10k rows < 10 min async | APPROVED provisional |
| P5 | Match 10k rows < 15 min async | APPROVED provisional |
| P6 | Audit query p95 < 1 s (1-yr indexed) | APPROVED provisional |
| P7 | 100 sustained users (4:1 r/w, 30-min soak) | APPROVED provisional |
| RPO | ≤ 15 min | APPROVED provisional |
| RTO | ≤ 4 h | APPROVED provisional |

Planning assumptions approved: ≤50 matrices/project, ≤10k
rows/matrix, ≤1M audit events/yr, 10× headroom.

**Governance G1–G9:**

| ID | Decision | Status |
|----|----------|--------|
| G1 | Quorum default = 1 primary + owner acceptance + 0 secondary; scoped overrides configurable | APPROVED |
| G2 | Retention durations OPEN; legal holds block purge; legal review before deployment | APPROVED (durations open) |
| G3 | Production platform deferred to M07; Docker dev + neutral interfaces | APPROVED |
| G4 | Vendor-neutral OIDC/SSO; dev-only local accounts denied in deployed envs | APPROVED |
| G5 | Vendor-neutral managed keys; encryption in transit + at rest; rotation | APPROVED |
| G6 | Hash-chain audit integrity APPROVED (verification/tx/recovery/perf tests required; doesn't replace backups/authz) | APPROVED |
| G7 | Purge = requester + independent approver; requester can't self-approve; Brian's admin status doesn't bypass; emergency exceptions need separate approval | APPROVED |
| G8 | Delegation ≤90 days default; >90-day extensions need independent authorization + audit | APPROVED |
| G9 | Progressive CI: unit/integration checks required no earlier than M03, only once executable/reliable; `validate` stays required | APPROVED |

## What remains OPEN (not approved by Q1–Q10, D1–D5, or DEVIN-011)

- ~~Numeric performance targets~~ — APPROVED provisional
  (DEVIN-011); benchmarking at M07.
- ~~Default approval-quorum numbers~~ — APPROVED (G1):
  1 primary + owner acceptance + 0 secondary default.
- Retention durations per class (Q5/D5/G2 explicitly deferred;
  legal review required before deployment).
- Production deployment platform (Q7/G3 deferred to M07).
- IdP product, KMS/key-management product (G4/G5 vendor-neutral),
  purge-authorizer roster (G7), delegation >90-day approver
  roster (G8), required-check expansion timing (G9: ≥M03 once
  checks exist).
- ~~Hash-chain vs manifest~~ — DECIDED (G6): hash chain.
- ~~Max delegation duration~~ — DECIDED (D3/G8): 90 days default,
  >90d needs independent authorization.
