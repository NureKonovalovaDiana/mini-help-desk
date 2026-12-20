# Mini Help Desk — Vertical Slices

## Slice A — Ticket Creation and Retrieval

### Requirements

- FR-01, FR-02.
- US-01, US-02.
- AC-01-01, AC-01-02, AC-01-03.
- AC-02-01, AC-02-02, AC-02-03.

### API

- POST /tickets
- GET /tickets
- GET /tickets/{id}

### References

- docs/requirements.md — sections 3 and 4.
- docs/architecture.md — sections 5 and 7.
- docs/api-contract.md — sections 2, 4.3, 4.4, 4.5.

### Allowed files

- app/database.py
- app/schemas.py
- app/services.py
- app/routes.py
- tests/test_tickets.py

### Acceptance tests

- T01 — minimal ticket creation and default values.
- T02 — title trimming and length validation.
- T03 — ticket list, details and HTTP 404.
- T13 — persistence after application restart.

## Slice B — Editing, Assignment and Status

### Requirements

- FR-03, FR-04, FR-05.
- US-03, US-04, US-05.
- AC-03-01, AC-03-02.
- AC-04-01, AC-04-02, AC-04-03.
- AC-05-01, AC-05-02, AC-05-03.

### API

- PATCH /tickets/{id}
- PATCH /tickets/{id}/status

### References

- docs/requirements.md — sections 3 and 4.
- docs/architecture.md — sections 5 and 7.
- docs/api-contract.md — sections 2, 3, 4.6, 4.7.

### Allowed files

- app/database.py
- app/schemas.py
- app/services.py
- app/routes.py
- tests/test_tickets.py

### Acceptance tests

- T07 — partial update and null validation.
- T08 — assignment and unassignment.
- T09 — valid and repeated status transitions.
- T10 — forbidden status transition.
- T14 — empty PATCH and unknown fields.

## Slice C — Comments

### Requirements

- FR-06.
- US-06.
- AC-06-01, AC-06-02, AC-06-03.

### API

- POST /tickets/{id}/comments
- GET /tickets/{id}/comments

### References

- docs/requirements.md — sections 3 and 4.
- docs/architecture.md — sections 5.3, 6 and 7.
- docs/api-contract.md — sections 2, 4.8, 4.9.

### Allowed files

- app/database.py
- app/schemas.py
- app/services.py
- app/routes.py
- tests/test_comments.py

### Acceptance tests

- T11 — comment creation, retrieval and validation.
- T12 — missing ticket and comments on closed tickets.

## Slice D — Filtering

### Requirements

- FR-07.
- US-07.
- AC-07-01, AC-07-02, AC-07-03.

### API

- GET /tickets?status=OPEN
- GET /tickets?priority=high
- GET /tickets?status=OPEN&priority=high

### References

- docs/requirements.md — sections 3 and 4.
- docs/api-contract.md — sections 2 and 4.4.
- docs/traceability.csv — FR-07.

### Allowed files

- app/services.py
- app/routes.py
- tests/test_tickets.py

### Acceptance tests

- T04 — status filtering and empty results.
- T05 — priority filtering and invalid values.
- T06 — combined filtering using AND logic.

### Experiment restriction

Do not implement this slice before the controlled
AI versus non-AI experiment.

The matches_status and matches_priority functions
must be implemented separately during the experiment.

## General restrictions

- FR-08 is excluded from Lab 2.
- Changes outside the selected slice require human approval.
- The agreed specification must remain unchanged.
- Acceptance tests must not be weakened.
