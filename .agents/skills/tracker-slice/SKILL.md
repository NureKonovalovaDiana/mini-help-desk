---
name: tracker-slice
description: Implement or fix a single Mini Help Desk vertical slice involving ticket creation, retrieval, editing, assignment, status transitions, comments, filtering, or related acceptance tests. Do not use for README editing, environment setup, Lab 1 documentation, or general programming questions.
---

# Tracker Slice Skill v1

## Purpose

Implement or fix one vertical slice of Mini Help Desk while preserving the agreed requirements and API contract.

## Workflow

1. Identify the exact slice ID: A, B, C, or D.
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

## Validation commands

- python -m pytest -q
- python -m ruff check app tests --select E4,E7,E9,F,I

## Human review checklist

- Verify that all acceptance tests pass.
- Verify that Ruff reports no errors.
- Run git diff --check before committing.
- Check that tests use temporary databases.
- Check that database initialization occurs during application startup.
- Verify that repeated initialization does not duplicate records.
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
