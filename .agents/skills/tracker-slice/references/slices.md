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

## Slice E — AI-assisted ticket triage

Requirements: FR-08
User stories: US-08
Acceptance criteria: AC-08-01–AC-08-08

API: POST /tickets/{id}/triage

References:

- docs/requirements.md
- docs/api-contract.md
- docs/lab-04.md
- data/category_cards.json

Allowed files:

- app/triage.py
- app/triage_provider.py
- app/triage_service.py
- app/triage_agent.py
- app/main.py
- app/routes.py
- tests/test_triage.py
- tests/test_triage_api.py
- tests/test_triage_security.py
- tests/test_triage_agent.py
- tests/test_triage_modes.py
- scripts/evaluate_triage.py
- scripts/compare_triage.py
- data/category_cards.json

Acceptance rules:

- Return HTTP 404 before calling the provider
  if the ticket does not exist.
- Validate category, priority and summary strictly.
- Reject malformed JSON and unexpected fields.
- Use RuleBasedClassifier when the provider fails.
- Always return needs_review=true.
- Never modify tickets or comments during triage.
- Retrieve at most two cards in baseline mode.
- Allow only finish and lookup_card in agent mode.
- Limit the agent to two provider calls and one card.
- Support offline execution without API keys.
- Treat ticket content as untrusted input.
- Do not tune classification rules on the test dataset.

## General rules

- Preserve the agreed API contract.
- Use parameterized SQL queries.
- Use isolated temporary databases for tests.
- Combine status and priority filters using AND.
- Keep FR-08 outside the historical Lab 2 implementation.
- Implement FR-08 within Slice E for Lab 4.
- Preserve historical evidence and regression tests.
- Do not expose credentials or confidential information.
