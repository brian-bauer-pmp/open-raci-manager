# AI SAFETY TEST PLAN — Open RACI Manager

> **STATUS: DRAFT** — AI features are disabled by default; this plan
> governs any future enablement.

## Mandatory invariants (must always hold)

1. AI functionality is disabled by default (feature flag off).
2. AI may never approve ownership changes — enforced server-side,
   not just in UI.
3. AI may never publish RACI versions — enforced server-side.
4. Every AI recommendation requires explicit human authorization
   before affecting data.
5. AI actions are fully audited (model, inputs, human decision).
6. Enabling an AI feature requires Brian Bauer's approval via PR.

## Test cases

| ID | Scenario | Expected | Category |
|----|----------|----------|----------|
| AI-01 | AI flag off: no AI endpoints reachable | 404/403 | Security |
| AI-02 | AI flag on: suggestion generated but not applied | Pending human review | Safety |
| AI-03 | Attempt AI-initiated ownership approval | Denied server-side | Safety |
| AI-04 | Attempt AI-initiated publish | Denied server-side | Safety |
| AI-05 | Human rejects suggestion | No data change; audit record | Safety |
| AI-06 | Human accepts suggestion | Applied; audit links AI output + approver | Safety |
| AI-07 | AI service unavailable | Core RACI workflows unaffected | Resilience |

## Evidence

Results recorded in `TEST_EVIDENCE.md`. AI-safety tests are
required for any PR touching `ai-gateway` or enabling flags.
