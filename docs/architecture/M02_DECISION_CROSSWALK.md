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

## What remains OPEN (not approved by Q1–Q10 or D1–D5)

- Retention durations per class (Q5/D5 explicitly deferred).
- Numeric performance targets P1–P7, RPO ≤15min, RTO ≤4h (Q6/D-series
  provisional only — per-row approve/amend requested).
- Default approval quorum numbers (D2 explicitly deferred).
- Production deployment platform (Q7 deferred to M07).
- IdP product, KMS/key-management product, purge-authorizer roster,
  hash-chain vs manifest (D5), required-check expansion (Q10),
  delegation exception policy (D3).
- ~~Max delegation duration~~ — DECIDED (D3): 90 days default.
