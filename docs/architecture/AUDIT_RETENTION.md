# AUDIT & RETENTION DESIGN — M02 (PROPOSED)

> **STATUS: PROPOSED — Q5 directionally approved by Brian
> (DEVIN-009): configurable retention classes confirmed; all
> durations remain OPEN pending policy approval (R-07).**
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

## Append-only enforcement

- DB role for app has INSERT+SELECT only on `audit_events`.
- No UPDATE/DELETE path in any module; corrections are new
  compensating events (`action='*.corrected'`).
- Quarterly audit-integrity check: verify hash chain or
  row-count invariants (mechanism TBD — open decision).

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

## Authorized deletion workflow (proposed)

1. Requester (U01) files deletion request with reason.
2. Independent approver (second U01 or Brian delegate) approves —
   mirrors admin-reassignment independence (PR-22).
3. System archives eligible records; emits `audit.purge` event
   listing IDs + hashes (content itself may be crypto-shredded
   for file payloads if policy allows).
4. `legal_hold` class records cannot be purged while hold active.

## Legal hold

- `retention_class='legal_hold'` blocks purge; hold/release
  themselves are audited events requiring U01 + independent auth.

## Open decisions for Brian

1. Retention periods per record class.
2. Whether audit events are hash-chained or periodically
   manifested.
3. Who besides Brian can authorize purges/holds.
4. GDPR-style erasure vs immutable-audit conflict resolution
   (R-07) — propose: pseudonymize actor PII in archived events
   while preserving event integrity.
