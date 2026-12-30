# AUDIT & RETENTION DESIGN — M02 (PROPOSED)

> **STATUS: PROPOSED — Q5 + D5 directionally approved by Brian
> (DEVIN-010): configurable retention classes, independently
> approved deletion, append-only audit + integrity verification.
> All retention durations remain OPEN pending policy/legal input
> (R-07).**
> Implements FR-05, PR-01/PR-02, NFR-06. Retention periods are
> NOT invented — policy decisions left OPEN (R-07).

## Audit-event schema

```json
{
  "id": "uuid",
  "occurred_at": "ISO-8601 UTC (server clock)",
  "actor": { "user_id": "uuid|null", "role_codes": ["U01"],
             "display_name": "..." },
  "action": "raci.publish | transfer.sign | import.confirm | ...",
  "entity": { "type": "raci_version", "id": "uuid" },
  "before": { "ref": "..." },
  "after":  { "ref": "..." },
  "request_id": "correlation id",
  "source": "api | worker | system",
  "detail": { "...": "action-specific payload, no secrets" }
}
```

- **Actor identity:** resolved `Principal`; system actions use
  `actor.user_id=null, role_codes=['SYSTEM']`.
- **Timestamps:** server-side `now()` only; client timestamps
  never trusted for audit ordering.
- **Before/after references:** entity snapshots or version refs —
  for large payloads store hash + ref, not full copies.
- **Approval evidence:** signatures store signatory identity,
  grant reference, decision, comment, `signed_at`; the audit event
  `signature.record` cross-references `approval_request_id` +
  `revision`.
- **Version relationships:** publish/compare/supersede events link
  `entity_id` to `raci_versions.id`; snapshots carry
  `snapshot_hash` for tamper evidence.

## Append-only enforcement (D5)

- DB role for app has INSERT+SELECT only on `audit_events`,
  `signatures`, and published `raci_versions`/`raci_version_*` —
  enforced by privileges + triggers, not application code alone.
- No UPDATE/DELETE path in any module; corrections are new
  compensating events (`action='*.corrected'`).

## Audit integrity verification (G6 — hash chain APPROVED,
DEVIN-011)

**Approved design: hash chain.** Each `audit_events` row stores
`prev_hash` + `row_hash = sha256(prev_hash || canonical_row)`;
the genesis row anchors to a signed genesis record. Tampering with
any row breaks the chain detectably. (Periodic-manifest alternative
considered and not selected.)

Design details required by G6:

- **Ordering:** chain order = commit order within a single-writer
  audit append path; concurrent inserts serialize on a chain-head
  lock (or per-partition chains with a manifest of heads —
  implementation choice for M06, must preserve total order
  evidence).
- **Concurrent-event behavior:** audit inserts are append-only and
  short; contention handled by retry-on-conflict of
  `prev_hash` read, never by reordering committed rows.
- **Verification:** scheduled job recomputes the chain and alerts
  on mismatch; results emitted as `audit.verify` events.
- **Checkpointing/recovery:** signed checkpoints every N events
  (N configurable) bound to chain head hash, enabling efficient
  verification resume and recovery-point evidence.
- **Performance assumption:** sha256 over canonical row is
  negligible vs insert cost at ≤1M events/year; must be confirmed
  by the M07 perf suite — if it threatens P-targets, batching
  strategy revisited (change request required).
- **Failure handling:** verification failure → alert + freeze
  purge operations until investigated (purge is the only audit-
  adjacent destructive path).
- **Scope honesty:** the hash chain detects tampering; it does
  NOT replace backups, DB privileges, or authorization controls.
- **Required tests (M06):** chain verification, concurrent-append
  ordering, checkpoint recovery, tamper-detection negative test,
  performance measurement.

## Retention policy (Q5 DECIDED direction — DEVIN-009)

- **Configurable retention classes confirmed:** `standard`,
  `extended`, `legal_hold` on `original_files` and versioned
  entities — values per class are configuration, not code.
- **Retention periods: remain OPEN** — require Brian/legal policy
  approval (R-07). Config keys proposed:
  `retention.audit_years`, `retention.import_files_years`,
  `retention.legal_hold_indefinite=true`.
- **Authorized deletion:** the independent-approval purge workflow
  below is the approved direction — requester (U01) + independent
  approver; `legal_hold` blocks purge; every purge emits
  `audit.purge` with IDs + hashes.
- Deletion is never physical for audit events; "deletion" =
  archival to cold storage with hash manifest.

## Authorized deletion workflow (D5 — DECIDED direction)

1. **Requester:** U01 files deletion/purge request with reason
   and record class.
2. **Independent approver (G7 — APPROVED):** a *different*
   authorized approver — second U01 or Brian's named delegate —
   approves; requester ≠ approver is enforced server-side
   (mirrors PR-22 independence). **Brian's administrative status
   does NOT bypass independent approval** — Brian may be a named
   approver but can never approve his own request; emergency
   exceptions require separately approved rules (none exist yet).
   Purge-approver roster beyond "second U01 or Brian delegate" is
   an OPEN Brian decision.
3. System verifies `retention_class != 'legal_hold'` and hold
   inactive; archives eligible records; emits `audit.purge`
   listing IDs + hashes (file payloads may be crypto-shredded if
   policy allows).
4. `legal_hold` records cannot be purged while hold active;
   hold/release are themselves independently approved, audited
   events.

## Legal hold

- `retention_class='legal_hold'` blocks purge; hold/release
  themselves are audited events requiring U01 + independent auth.

## Open decisions for Brian

1. Retention periods per record class (**durations OPEN** — G2;
   no silent indefinite-retention assumption; **legal review
   required before deployment**).
2. ~~Hash-chain vs periodic manifest~~ — DECIDED (G6): hash
   chain approved.
3. Purge/hold approver roster beyond "second U01 or Brian
   delegate" (G7 independence rules approved).
4. GDPR-style erasure vs immutable-audit conflict resolution
   (R-07) — propose: pseudonymize actor PII in archived events
   while preserving event integrity; needs legal input.
