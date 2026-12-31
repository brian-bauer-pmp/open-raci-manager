# SCALABILITY — Open RACI Manager

> **STATUS: DRAFT** — targets to be confirmed by Brian Bauer.

## Current scale assumptions (draft)

- Single organization deployment.
- Tens to low hundreds of concurrent users.
- RACI matrices in the range of thousands of activities.
- Spreadsheet imports of moderate size (tens of thousands of rows).

## Design provisions for scale

1. **Modular monolith first:** module boundaries allow future
   extraction of hot modules (e.g., `matching`, `import`) into
   separate services without rewriting domain logic.
2. **Stateless API tier:** request handlers hold no in-process
   session state, enabling horizontal scaling later.
3. **Async import/matching:** long-running import and matching
   jobs should be queued rather than executed inline.
4. **Indexed queries:** audit and matrix queries must use indexes
   on actor, timestamp, and matrix identifiers.
5. **Pagination:** all list endpoints must support pagination.

## Non-goals for MVP

- Multi-tenant SaaS operation.
- Real-time collaboration.
- Sub-second matching at very large scale.

## Triggers for revisiting

- Import jobs routinely exceeding synchronous timeouts.
- Concurrent user counts exceeding initial assumptions.
- Matching latency impacting user acceptance.
