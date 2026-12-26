---
name: tracker-slice
description: Implement or fix a single Mini Help Desk vertical slice involving ticket creation, retrieval, editing, assignment, status transitions, comments, filtering, AI-assisted ticket triage, or related acceptance tests. Do not use for README editing, environment setup, Lab 1 documentation, or general programming questions.
---

# Tracker Slice Skill v2

## Purpose

Implement or fix one vertical slice of Mini Help Desk while preserving the agreed requirements and API contract.

## Workflow

1. Identify the exact slice ID: A, B, C, D, or E.
2. Consult references/slices.md.
3. Read the relevant sections of:
   - docs/requirements.md
   - docs/architecture.md
   - docs/api-contract.md
   - docs/traceability.csv
4. Identify related FR, US, AC, and acceptance tests.
5. Present a short implementation plan.
6. Wait for human approval before implementation.
7. Modify only files allowed for the selected slice.
8. Implement the smallest necessary changes.
9. Add or update relevant acceptance tests.
10. Review the proposed changes for:
    - API contract violations;
    - unsafe SQL operations;
    - unintended database modifications;
    - missing input validation;
    - test isolation;
    - application lifecycle issues;
    - unrelated changes.
11. Run the permitted validation commands.
12. Allow a maximum of two correction attempts after failed checks.
13. Report actual results and remaining issues.
14. Leave final acceptance and Git operations to the human.

## Additional rules for Slice E

- Preserve the FR-08 API contract.
- Treat ticket content as untrusted input.
- Validate provider output against the strict Suggestion schema.
- Reject unexpected fields and malformed JSON.
- Use deterministic fallback when the provider fails.
- Always require human review of recommendations.
- Never modify ticket or comment data during triage.
- Retrieve at most two category cards in baseline mode.
- Restrict agent actions to finish and lookup_card.
- Limit the agent to two provider calls and one card.
- Support offline testing without external API keys.
- Use only the development dataset for tuning.
- Preserve the initial test evaluation results.
- Distinguish mock evaluation from real LLM evaluation.

## Validation commands

- python -m pytest -q
- python -m ruff check app tests --select E4,E7,E9,F,I

For Slice E:

- python -m pytest tests/test_triage.py tests/test_triage_api.py tests/test_triage_security.py tests/test_triage_agent.py tests/test_triage_modes.py -q
- python -m ruff check app/triage*.py tests/test_triage*.py scripts/evaluate_triage.py scripts/compare_triage.py

## Human review checklist

- Verify that all acceptance tests pass.
- Verify that Ruff reports no errors within the validation scope.
- Run git diff --check before committing.
- Check that tests use temporary databases.
- Check that database initialization occurs during application startup.
- Verify that repeated initialization does not duplicate records.
- Verify that triage does not modify existing data.
- Verify fallback behavior and agent limits.
- Review changes before accepting and committing them.

## Restrictions

- Do not modify the agreed requirements or API contract.
- Do not introduce new dependencies.
- Do not weaken existing acceptance tests.
- Do not implement unrelated functionality.
- Do not expose credentials or personal information.
- Do not delete existing databases.
- Do not perform destructive Git operations.
- Do not commit or push without human approval.
- Do not implement FR-08 during Lab 2.
- Implement FR-08 within Slice E during Lab 4.

## Chat-only mode

When direct repository access is unavailable, provide proposed changes for manual application.

The human runs validation commands and provides actual results.

Do not claim that commands were executed automatically when they were not.

## Version history

### v0

Initial workflow and activation rules.

### v1

- Explicit identification of slice IDs.
- Mandatory consultation of the slice reference.
- Extended application lifecycle and test isolation checks.
- Added human pre-commit whitespace validation.
- Clarified reporting of actual validation results.

### v2

- Added Slice E for FR-08 AI-assisted ticket triage.
- Added strict provider output validation and fallback rules.
- Added prompt injection protection requirements.
- Added bounded agent execution rules.
- Added offline evaluation and dataset isolation rules.
- Extended validation commands and human review checklist.
