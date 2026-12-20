---
name: tracker-slice
description: Implement or fix a single Mini Help Desk vertical slice involving ticket creation, retrieval, editing, assignment, status transitions, comments, filtering, or related acceptance tests. Do not use for README editing, environment setup, Lab 1 documentation, or general programming questions.
---

# Tracker Slice

## Purpose

Implement one vertical slice of Mini Help Desk while preserving the agreed requirements, architecture and API contract.

## Required references

- docs/requirements.md
- docs/architecture.md
- docs/api-contract.md
- docs/traceability.csv
- references/slices.md

## Workflow

1. Identify the requested vertical slice.
2. Read only the relevant specification sections.
3. Identify the related FR, US, AC and test scenarios.
4. Prepare a short implementation plan.
5. Request human approval before modifying code.
6. Implement the smallest necessary change.
7. Add or update relevant automated tests.
8. Inspect the diff for unexpected or risky changes.
9. Run the permitted verification commands.
10. Report actual results and remaining issues.

## Implementation rules

- Follow the agreed API contract.
- Modify only files permitted for the selected slice.
- Preserve existing application behavior.
- Use parameterized SQL queries.
- Validate input data before database changes.
- Preserve database integrity and persistence.
- Use a separate temporary database for tests.
- Reject unknown request fields.
- Keep business logic separate from API routes.
- Do not implement FR-08.

## Restrictions

- Do not modify the agreed specification.
- Do not introduce new API endpoints.
- Do not add or upgrade dependencies.
- Do not weaken or remove acceptance tests.
- Do not implement unrelated features.
- Do not access credentials or confidential data.
- Do not delete the working database.
- Do not execute destructive commands.
- Do not commit or push changes without human approval.

## Verification

Permitted commands:

```bash
python -m pytest -q
python -m ruff check app tests --select E4,E7,E9,F,I
```

If verification fails, make no more than two correction attempts.

If failures remain, stop and report them to the human reviewer.

## Final report

Provide:

- Selected slice.
- Related FR, US and AC.
- Modified files.
- Implemented functionality.
- Added or updated tests.
- Actual Pytest results.
- Actual Ruff results.
- Remaining risks or unresolved issues.

Never claim that tests passed unless they were executed.

In chat-only mode, provide proposed changes and ask the human to run verification commands locally.

The human reviewer makes the final acceptance decision.
