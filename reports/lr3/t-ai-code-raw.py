
"""AI-generated contract tests for Mini Help Desk.

Laboratory work 3 — Step 2: AI-assisted Test Generation.
Test oracle source: CONTRACT-LR2.
Baseline: lab02-implemented.
Test cases: AI-T01–AI-T08.
"""

from datetime import datetime, timedelta


def _create_ticket(
    client,
    title="Printer problem",
    priority="medium",
):
    """Create a ticket through the public API."""
    response = client.post(
        "/tickets",
        json={
            "title": title,
            "priority": priority,
            "requester_id": 1,
        },
    )

    assert response.status_code == 201

    ticket = response.json()

    assert type(ticket["id"]) is int
    assert ticket["status"] == "OPEN"
    assert ticket["title"] == title
    assert ticket["priority"] == priority
    assert ticket["requester_id"] == 1

    return ticket


def _get_ticket(client, ticket_id):
    """Read the complete persisted Ticket representation."""
    response = client.get(f"/tickets/{ticket_id}")

    assert response.status_code == 200

    ticket = response.json()

    assert ticket["id"] == ticket_id

    return ticket


def _set_status(client, ticket_id, status):
    """Prepare a ticket using an allowed status transition."""
    response = client.patch(
        f"/tickets/{ticket_id}/status",
        json={"status": status},
    )

    assert response.status_code == 200

    ticket = response.json()

    assert ticket["id"] == ticket_id
    assert ticket["status"] == status

    return ticket


def _parse_utc_timestamp(value):
    """Validate an ISO 8601 timestamp with a UTC offset."""
    assert isinstance(value, str)

    timestamp = datetime.fromisoformat(
        value.replace("Z", "+00:00")
    )

    assert timestamp.tzinfo is not None
    assert timestamp.utcoffset() == timedelta(0)

    return timestamp


def test_ai_t01_patch_atomicity_invalid_assignee(client):
    """AI-T01: FR-03 / AC-03-02; FR-04 / AC-04-03."""
    ticket = _create_ticket(
        client,
        title="Printer problem",
        priority="medium",
    )
    ticket_id = ticket["id"]
    url = f"/tickets/{ticket_id}"

    # Arrange: assign an existing support specialist.
    response = client.patch(
        url,
        json={"assignee_id": 2},
    )

    assert response.status_code == 200
    assert response.json()["assignee_id"] == 2

    before = _get_ticket(client, ticket_id)

    assert before["priority"] == "medium"
    assert before["assignee_id"] == 2

    # Act: combine a valid update with an invalid assignment.
    response = client.patch(
        url,
        json={
            "priority": "high",
            "assignee_id": 999,
        },
    )

    # Assert: reject the entire update.
    assert response.status_code == 422

    after = _get_ticket(client, ticket_id)

    assert after == before


def test_ai_t02_unique_ids_and_exact_titles(client):
    """AI-T02: FR-01 / AC-01-01; FR-02 / AC-02-02; NFR-04."""

    # Arrange and act: create two independent tickets.
    first = _create_ticket(
        client,
        title="Save button",
    )

    second = _create_ticket(
        client,
        title="O'Brien",
    )

    # Assert: server-generated integer IDs are unique.
    assert type(first["id"]) is int
    assert type(second["id"]) is int
    assert first["id"] != second["id"]

    # POST responses preserve the exact titles.
    assert first["title"] == "Save button"
    assert second["title"] == "O'Brien"

    # Both tickets remain independently accessible.
    first_saved = _get_ticket(client, first["id"])
    second_saved = _get_ticket(client, second["id"])

    assert first_saved["title"] == "Save button"
    assert second_saved["title"] == "O'Brien"

    assert first_saved == first
    assert second_saved == second


def test_ai_t03_forbidden_open_to_closed(client):
    """AI-T03: FR-05 / AC-05-02."""
    ticket = _create_ticket(client)
    ticket_id = ticket["id"]

    before = _get_ticket(client, ticket_id)

    assert before["status"] == "OPEN"

    # Act: attempt a forbidden direct transition.
    response = client.patch(
        f"/tickets/{ticket_id}/status",
        json={"status": "CLOSED"},
    )

    assert response.status_code == 409

    after = _get_ticket(client, ticket_id)

    assert after == before


def test_ai_t04_forbidden_in_progress_to_open(client):
    """AI-T04: FR-05 / AC-05-02."""
    ticket = _create_ticket(client)
    ticket_id = ticket["id"]

    # Arrange: OPEN -> IN_PROGRESS is allowed.
    _set_status(client, ticket_id, "IN_PROGRESS")

    before = _get_ticket(client, ticket_id)

    assert before["status"] == "IN_PROGRESS"

    # Act: attempt a forbidden transition.
    response = client.patch(
        f"/tickets/{ticket_id}/status",
        json={"status": "OPEN"},
    )

    assert response.status_code == 409

    after = _get_ticket(client, ticket_id)

    assert after == before


def test_ai_t05_forbidden_closed_to_in_progress(client):
    """AI-T05: FR-05 / AC-05-02."""
    ticket = _create_ticket(client)
    ticket_id = ticket["id"]

    # Arrange: reach CLOSED through allowed transitions.
    _set_status(client, ticket_id, "IN_PROGRESS")
    _set_status(client, ticket_id, "CLOSED")

    before = _get_ticket(client, ticket_id)

    assert before["status"] == "CLOSED"

    # Act: attempt to reopen the closed ticket.
    response = client.patch(
        f"/tickets/{ticket_id}/status",
        json={"status": "IN_PROGRESS"},
    )

    assert response.status_code == 409

    after = _get_ticket(client, ticket_id)

    assert after == before


def test_ai_t06_idempotent_open_to_open(client):
    """AI-T06: FR-05 / AC-05-03."""
    ticket = _create_ticket(client)
    ticket_id = ticket["id"]

    before = _get_ticket(client, ticket_id)

    assert before["status"] == "OPEN"

    # Act: repeat the current status.
    response = client.patch(
        f"/tickets/{ticket_id}/status",
        json={"status": "OPEN"},
    )

    assert response.status_code == 200

    # The complete PATCH response must remain unchanged.
    assert response.json() == before

    after = _get_ticket(client, ticket_id)

    assert after == before


def test_ai_t07_idempotent_in_progress_to_in_progress(client):
    """AI-T07: FR-05 / AC-05-03."""
    ticket = _create_ticket(client)
    ticket_id = ticket["id"]

    # Arrange: OPEN -> IN_PROGRESS is allowed.
    _set_status(client, ticket_id, "IN_PROGRESS")

    before = _get_ticket(client, ticket_id)

    assert before["status"] == "IN_PROGRESS"

    # Act: repeat the current status.
    response = client.patch(
        f"/tickets/{ticket_id}/status",
        json={"status": "IN_PROGRESS"},
    )

    assert response.status_code == 200

    # Neither business fields nor timestamps may change.
    assert response.json() == before

    after = _get_ticket(client, ticket_id)

    assert after == before


def test_ai_t08_successful_multi_field_patch(client):
    """AI-T08: FR-03 / AC-03-01."""
    ticket = _create_ticket(
        client,
        title="Printer problem",
        priority="medium",
    )
    ticket_id = ticket["id"]

    before = _get_ticket(client, ticket_id)

    changes = {
        "title": "Updated printer problem",
        "priority": "high",
    }

    # Both supplied fields must represent actual changes.
    assert before["title"] != changes["title"]
    assert before["priority"] != changes["priority"]

    # Act: update two allowed fields in one PATCH.
    response = client.patch(
        f"/tickets/{ticket_id}",
        json=changes,
    )

    assert response.status_code == 200

    updated = response.json()

    # Assert: exact values of the supplied fields.
    assert updated["title"] == changes["title"]
    assert updated["priority"] == changes["priority"]

    # updated_at is server-managed and must be a valid
    # ISO 8601 UTC timestamp.
    _parse_utc_timestamp(before["updated_at"])
    _parse_utc_timestamp(updated["updated_at"])

    # Construct the expected complete representation.
    # Only supplied fields and updated_at may differ.
    expected = {
        **before,
        **changes,
        "updated_at": updated["updated_at"],
    }

    assert updated == expected

    # Verify that the complete result was persisted.
    after = _get_ticket(client, ticket_id)

    assert after == updated
