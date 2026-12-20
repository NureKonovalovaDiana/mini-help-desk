# Mini Help Desk Vertical Slices

## Slice A — Ticket creation and retrieval

Requirements: FR-01, FR-02
User stories: US-01, US-02
Acceptance tests: T01, T02, T03, T13

References:

- docs/requirements.md: sections 3 and 4
- docs/architecture.md: section 9
- docs/api-contract.md: sections 4.3–4.5

Allowed files:

- app/database.py
- app/schemas.py
- app/services.py
- app/routes.py
- tests/test_tickets.py
- tests/test_persistence.py

## Slice B — Editing, assignment and status transitions

Requirements: FR-03, FR-04, FR-05
User stories: US-03, US-04, US-05
Acceptance tests: T07, T08, T09, T10, T14

References:

- docs/requirements.md: sections 3 and 4
- docs/architecture.md: section 9
- docs/api-contract.md: sections 3, 4.6 and 4.7

Allowed files:

- app/database.py
- app/schemas.py
- app/services.py
- app/routes.py
- tests/test_tickets.py

## Slice C — Ticket comments

Requirements: FR-06
User stories: US-06
Acceptance tests: T11, T12

References:

- docs/requirements.md: sections 3 and 4
- docs/architecture.md: section 9
- docs/api-contract.md: sections 4.8 and 4.9

Allowed files:

- app/database.py
- app/schemas.py
- app/services.py
- app/routes.py
- tests/test_comments.py

## Slice D — Ticket filtering

Requirements: FR-07
User stories: US-07
Acceptance tests: T04, T05, T06

References:

- docs/requirements.md: sections 3 and 4
- docs/architecture.md: section 9
- docs/api-contract.md: section 4.4

Allowed files:

- app/services.py
- app/routes.py
- tests/test_tickets.py
- tests/test_filters.py

## General rules

- Preserve the agreed API contract.
- Use parameterized SQL queries.
- Use isolated temporary databases for tests.
- Combine status and priority filters using AND.
- Keep FR-08 outside the Lab 2 implementation.
