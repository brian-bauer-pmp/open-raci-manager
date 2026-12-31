# PRIVACY & RETENTION DECISION PACKET — Open RACI Manager
Version: 0.2 | Status: DIRECTION APPROVED (Option A) — Brian DEVIN-019 WP1; durations/exceptions/legal specifics remain OPEN |
Owner: Brian Bauer | Author: Devin with X02 (simulated review) |
Date: 2026-12-31 | Linked: R-07, PRIV-01..04, AUDIT_RETENTION.md,
SECURITY.md, GOVERNANCE_PRD NFR-02 | X02 verdict: CONDITIONAL

This packet prepares a Brian decision. **No retention duration,
deletion policy, or legal interpretation is set here.** All
values are options awaiting approval.

## 1. Data-class inventory (as-built, migrations 0001–0004)

| Data class | Tables | Personal data? | Sensitivity | Purpose | Minimization notes | Retention trigger (proposed) | Deletion/archival constraint | Legal/operational dependency | Access | Testable requirement |
|---|---|---|---|---|---|---|---|---|---|---|
| User accounts | users | Yes — email, display name | Medium | Authentication/authorization identity | Email required; no DOB/PII beyond identity | Account lifecycle + legal hold | Soft-delete/status only; audit refs must survive | Employment/contractual | U01 admin; self via /me | PRIV-02 |
| Role/grant records | user_roles, app_roles, signatory_grants | Indirect (user_id links) | Medium | Authorization evidence | Role codes + scope only | Grant validity window + audit need | Grants revocable; history retained in audit_events | Separation-of-duties evidence | Scoped U01; self via /me | PRIV-03 |
| RACI content — live | raci_matrices, raci_rows, persons, assignments | Yes — person names/responsibilities in RACI cells | Medium-High | Product core data | Only fields needed for RACI semantics | Matrix lifecycle | Drafts editable; published versions immutable | Product purpose | Role-scoped | PRIV-02 |
| RACI content — published versions | raci_versions, raci_version_rows, raci_version_assignments | Yes (same as above, frozen) | High | Immutable history — core value prop | n/a (immutable by design) | Indefinite while product records exist | **Cannot be destructively rewritten** — conflicts with erasure requests → R-07 | Audit/compliance requirement | Role-scoped read | PRIV-01 |
| Spreadsheet imports | (import pipeline — M03, not yet built) | Possibly — arbitrary file content | High | Migration fidelity | TBD at M03 | Import lineage + reconciliation | Import audit trail must persist | Data-migration audit | U01/U04 per policy | PRIV-02/03 (M03) |
| Ownership transfers & signatures | ownership_transfers, approval_requests, approval_policies, signatures, admin_reassignments | Yes — signatory identities | High | Approval evidence | Signatory IDs + timestamps only | Legal hold for sign-off evidence | Signatures INSERT-only (trigger-enforced); cannot delete | Non-repudiation requirement | Scoped U01 + signatories | PRIV-01/03 |
| Audit events | audit_events | Indirect (actor/entity IDs) | High | Accountability trail | Event metadata only | **OPEN — R-07** | Append-only; deletion breaks audit chain | Compliance/audit requirement | U01/U02 scoped views | PRIV-01 |
| User preferences | user_preferences | Low — font size etc. | Low | UX personalization | Minimal by design | Account lifecycle | Deletable with account | n/a | Self only | PRIV-02 |
| Test data | disposable test DB only | Synthetic only — policy forbids real data | n/a | Test fixtures | Synthetic by rule | Ephemeral (triple-guard cleanup) | Full teardown permitted | n/a | Test roles | Guard tests exist |

## 2. Retention alternatives (R-07 decision required)

The core tension: **immutable published versions + audit_events +
signatures are append-only by design**, while privacy regimes
(GDPR-style) may require erasure of personal data. Three
alternatives:

| Option | Approach | Tradeoffs | Recommendation |
|---|---|---|---|
| A — Time-based retention with archive | Published versions/audit kept N years (duration = Brian decision), then archived to cold storage or crypto-shredded per policy | Preserves immutability in active DB; archive still holds PII unless encrypted-shredded; needs durable archive infra (M07 platform decision) | **Recommended** — matches AUDIT_RETENTION.md direction; requires Brian to set N and approve archive mechanism |
| B - Cryptographic erasure | Encrypt PII fields at write; destroy key per retention period → data becomes unrecoverable while rows persist | Elegant erasure without breaking append-only; adds key-management dependency (KMS vendor OPEN); complexity now, benefit later | Viable M06+ enhancement; premature before platform/KMS decisions |
| C - Status-quo indefinite | Keep everything indefinitely; handle erasure requests manually case-by-case | Zero build cost now; accumulates legal exposure; manual process doesn't scale; conflicts with "governed" positioning | Not recommended beyond MVP |

**Devin/X02 recommendation:** Option A as the MVP policy
framework, with Option B as the M06+ evolution path. Immediate
needs from Brian: (1) retention duration(s) for published
versions, audit_events, signatures/transfers, user accounts;
(2) whether archive-then-delete or delete-with-certificate is
required; (3) legal review sign-off (AUDIT_RETENTION.md already
flags legal review).

## 3. PRIV-01..04 mapping (X02 acceptance tests — NOT YET TESTABLE)

| Test ID | Objective | Evidence required | Milestone trigger | Current status |
|---|---|---|---|---|
| PRIV-01 | Retention-deletion vs immutable-history coherence | Policy doc + enforcement mechanism + test proving no silent rewrite | M06 (audit module) | NOT YET TESTABLE |
| PRIV-02 | Personal-data inventory completeness | This inventory ratified + schema fields tagged | M03 (imports add PII surface) | NOT YET TESTABLE — inventory PROPOSED |
| PRIV-03 | Export authorization negative tests | Export endpoints (M05/M06) + authz denials audited | M05/M06 | NOT YET TESTABLE |
| PRIV-04 | No unreviewed PII path to AI | AI gateway boundary review (AI_READINESS.md) + flag tests | M05/M07 | NOT YET TESTABLE |

## 4. Immediate controls already in place (verified)

- Audit events + denial auditing committed before error raise.
- Signatures INSERT-only via trigger; `raci_app` cannot bypass
  immutability (test-enforced).
- Test data synthetic-only (policy + guard tests).
- /me exposes only own preferences; no bulk PII export exists.
- SECURITY.md defines secrets/least-privilege handling.

## 5. Brian decision required

1. Choose retention framework (recommend A; B deferred to M06+).
2. Set durations per data class (or delegate ranges to X02
   proposal for ratification).
3. Approve/adjust erasure mechanism (archive vs crypto-erase).
4. Commission legal review (AUDIT_RETENTION.md open item).
Until decided: **R-07 stays OPEN; all PRIV tests stay NOT YET
TESTABLE; X02 verdict stays CONDITIONAL.**
