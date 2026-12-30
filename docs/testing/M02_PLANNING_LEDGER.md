# M02 PLANNING ACCEPTANCE LEDGER — Open RACI Manager

> **STATUS: PROPOSED/DRAFT** — M02 is PLANNING ONLY; implementation
> not authorized. This ledger tracks planning deliverables, not
> milestone completion. M02 cannot close until Brian approves the
> decision package AND implementation is separately authorized.

## Planning deliverables checklist

| # | Deliverable | Doc | Status |
|---|-------------|-----|--------|
| 1 | M02 architecture specification | MODULES.md | PROPOSED |
| 2 | Module responsibility matrix | MODULES.md | PROPOSED |
| 3 | Proposed PostgreSQL data model | DATA_MODEL_M02.md | PROPOSED |
| 4 | Permission matrix | AUTHZ_MODEL.md | PROPOSED |
| 5 | Ownership approval state machine | OWNERSHIP_STATE_MACHINE.md | PROPOSED |
| 6 | Spreadsheet format specification | SPREADSHEET_SPEC.md | PROPOSED |
| 7 | API contract specification | API_CONTRACTS.md | PROPOSED |
| 8 | Audit & retention design | AUDIT_RETENTION.md | PROPOSED |
| 9 | Security & scalability plan | SECURITY_SCALABILITY.md | PROPOSED |
| 10 | Testing architecture | TESTING_ARCHITECTURE.md | PROPOSED |
| 11 | Requirements traceability update | TRACEABILITY.md | Updated |
| 12 | GitHub backlog & dependencies | Issues #3–#6, #10–#23 | Updated |
| 13 | Architecture decision package | M02_DECISION_PACKAGE.md | PROPOSED |
| 14 | Risks & decision logs | RISK_REGISTER.md, DECISION_LOG.md | Updated |
| 15 | This ledger | M02_PLANNING_LEDGER.md | — |

## Open decisions blocking implementation

| ID | Decision | Blocks | Owner |
|----|----------|--------|-------|
| Q1 | OIDC vs local-accounts auth | M02-04 implementation | Brian |
| Q2 | Org/project scoping depth | data model finalization | Brian |
| Q3 | Signatory grant delegation rules | ownership module | Brian |
| Q4 | Secondary-signatory quorum default | state machine | Brian |
| Q5 | Retention periods / legal hold policy | audit module (R-07) | Brian |
| Q6 | Performance targets confirmation | perf testing | Brian (issue #5) |
| Q7 | Deployment platform (VPS vs PaaS) | M07 planning | Brian |
| Q8 | Encryption-at-rest level | security impl | Brian |
| Q9 | CSV exclusion confirmation (not approved for MVP) | spreadsheet spec | Brian — stated in DEVIN-008 preamble |
| Q10 | Additional required CI checks beyond `validate` | branch protection update | Brian |

## Verification status

- D1/D2/D3 planning validations: see TEST_EVIDENCE.md DEVIN-008.
- All documents marked PROPOSED/DRAFT — nothing approved
  unilaterally.
