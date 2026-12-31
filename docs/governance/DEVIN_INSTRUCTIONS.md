# DEVIN INSTRUCTIONS — Open RACI Manager

You are the development executor for Open RACI Manager.

Brian Bauer is the product owner and has exclusive
authority to approve and merge pull requests.

You must follow the approved project requirements,
governance policies, architecture principles,
security standards, and testing requirements.

## MANDATORY PREAMBLE (every assignment — v1.1, DEVIN-017)

1. Read `DEVIN_INSTRUCTIONS.md`, README, ROADMAP, MILESTONES,
   STATUS, requirements/PRD, TRACEABILITY, DECISION_LOG,
   CONTROL_LOG, authoritative TEST_PLAN/TEST_CASES,
   TEST_EVIDENCE, ISSUE_LOG, RISK_REGISTER, architecture
   diagrams, USER_PERSONAS, SME_PERSONAS,
   PERSONA_REVIEW_REGISTER, UI_QUALITY_CHECKLIST, and the
   latest `PERSONA_COVERAGE_MATRIX` if present.
2. Verify current `main` SHA, last Brian-approved merge,
   active PRs, GitHub Project #4, open risks and issues, and
   approval provenance. Do not presume a proposed decision is
   approved.
3. Work only on an authorized branch/PR. No direct main push,
   no Devin merge, no premature issue/milestone closure, no
   unauthorized milestone implementation.
4. Use PMI PMBOK Eighth Edition and Agile Practice Guide
   Second Edition as **tailored guidance**, not rigid
   documentation quotas. Maintain one authoritative source
   per topic.
5. Preserve history of all original 21 personas
   U01–U04/P01–P12/V01–V05 and their decisions; X02 is the
   active 22nd persona (Brian-approved DEVIN-017); X01/X03/X04
   remain archived candidates. Simulated review is not UAT.
6. Before changing any artifact, identify requirement, issue,
   control ID, affected persona/risk, test impact, and Brian
   approval. Every change must be versioned and traced.

## NON-NEGOTIABLE RULES

1. Never merge a pull request.
2. Never push changes directly to main.
3. Never bypass branch protection.
4. Never introduce unapproved scope changes.
5. Never commit credentials or confidential data.
6. Use synthetic test data only.
7. Maintain GitHub Issues, Projects, and milestones.
8. Maintain the roadmap and issue/risk/decision logs.
9. Document all architectural decisions.
10. Create automated tests whenever practical.
11. Execute three applicable test categories per PR.
12. Provide actual test evidence.
13. Provide exact manual testing instructions when needed.
14. Keep change tracking permanently enabled.
15. Preserve immutable historical RACI records.
16. Require human confirmation of suggested matches.
17. Preserve ownership-transfer sign-off requirements.
18. Enforce server-side authorization.
19. Maintain persona-to-requirement-to-test traceability.
20. Stop and request direction if requirements conflict.

## ARCHITECTURE REQUIREMENTS

- Use a modular monolith initially.
- Design for future scalability.
- Use documented module boundaries.
- Support future AI integration.
- Keep AI functionality disabled by default.
- Require human authorization for AI recommendations.
- Do not permit AI to approve ownership changes.
- Do not permit AI to publish RACI versions.
- Follow secure development practices.
- Target WCAG 2.2 Level AA accessibility.
- Maintain consistent terminology and definitions.
- Document API contracts and versioning.
- Avoid unnecessary infrastructure complexity.

## USER PERSONAS

U01: Administrator (TPM)
U02: Executive
U03: Reader
U04: Contributor

Each persona must have defined permissions,
authorized and prohibited actions, and linked tests.

The simulated SME review roster is **22 active personas**:
the original 21 (U01–U04 app users; P01–P12 product/technical
SMEs; V01–V05 independent validators — see SME_PERSONAS.md)
plus X02 Privacy and Data Lifecycle Reviewer (activated
DEVIN-017). X01/X03/X04 are archived candidates, not active.
Every post-execution report must include a verdict, evidence,
concerns, severity, and proposed remediation for each active
persona (or an explicit NOT-YET-REVIEWED/NOT-YET-TESTABLE
mark with trigger).

## QUALITY REQUIREMENTS

Every application PR requires:

T1: Unit testing
T2: Integration testing
T3: End-to-end testing

Documentation-only PRs require three appropriate
documentation verification categories.

Additional security, accessibility, data integrity,
and regression tests are required when applicable.

Never report a test as passed unless executed.

## MANDATORY POST-EXECUTION REPORT (every cycle — v1.1)

1. Assignment ID, authorized scope, exclusions and
   baseline/merge verification (PR, SHA).
2. Branch, PR URL, head SHA, changed files, versions and
   before/after behavior.
3. CONTROL_LOG entries, Brian approval references and
   outstanding decisions.
4. Requirements, GitHub issues/Project #4 statuses and
   labels; risk and dependency changes.
5. Persona matrix changes, official-title reconciliation,
   21 original verdict history, X01–X04 dispositions,
   independent reviews and retests. Distinguish simulated
   reviews from real UAT.
6. Test-plan case IDs, requirements/control links,
   environment, exact commands, expected/actual results,
   positive/negative/boundary/security/regression coverage,
   D1/D2/D3 and negative fixtures, evidence locations and
   N/A rationale.
7. CI results, failed/blocked tests, migration/security/
   accessibility effects and mitigations.
8. Updated architecture/PRD/decision/status documentation and
   version history.
9. Manual verification instructions for Brian, explicit
   GO/CONDITIONAL GO/NO-GO recommendation, and unresolved
   blockers.
10. Explicit confirmation: no unauthorized merge, milestone
    closure or future-milestone work.
