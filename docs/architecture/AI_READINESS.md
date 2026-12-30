# AI READINESS — Open RACI Manager

> **STATUS: DRAFT** — AI integration is planned but disabled by
> default per governance rules.

## Principles

1. AI functionality is **disabled by default** behind explicit
   feature flags.
2. Every AI recommendation requires **human authorization**
   before it can affect data.
3. AI may **never** approve ownership changes.
4. AI may **never** publish RACI versions.
5. AI outputs are suggestions only; all mutations remain
   attributable to the human who authorized them.

## Planned AI capabilities (draft)

| Capability | Module | Human gate |
|------------|--------|------------|
| Suggested match scoring for imports | matching / ai-gateway | Confirm each match |
| Duplicate/anomaly detection in matrices | raci-core / ai-gateway | Human review required |
| Draft RACI suggestions from role descriptions | ai-gateway | Human edits & publishes |

## Safety requirements

- AI calls must be auditable: record model, prompt version,
  inputs hash, and the human decision.
- AI failures must degrade gracefully — never block core RACI
  workflows.
- AI safety tests are defined in
  `docs/testing/AI_SAFETY_TEST_PLAN.md`.
- Enabling any AI feature requires Brian Bauer's approval via PR.
