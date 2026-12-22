
"""Additional contract tests for Mini Help Desk.

Laboratory work 3 — Step 2.4.
Test oracle source: CONTRACT-LR2.
Test scenarios: ST-T01–ST-T04.
"""

import pytest


def _create_sample_ticket(client):
    response = client.post(
        "/tickets",
        json={
            "title": "Printer connection problem",
            "description": "Printer is not responding",
            "category": "hardware",
            "priority": "medium",
            "requester_id": 1,
        },
    )

    assert response.status_code == 201
    return response.json()


def _get_tickets(client):
    response = client.get("/tickets")

    assert response.status_code == 200
    return response.json()


# ST-T01 — FR-01 / AC-01-03
def test_st_t01_nonexistent_requester(client):
    _create_sample_ticket(client)

    before = _get_tickets(client)

    # Verify that requester ID 999 does not exist.
    users_response = client.get("/users")

    assert users_response.status_code == 200

    users = users_response.json()

    assert all(
        user["id"] != 999
        for user in users
    )

    # Attempt to create a ticket with a nonexistent requester.
    response = client.post(
        "/tickets",
        json={
            "title": "Network connection problem",
            "description": "Network is unavailable",
            "category": "hardware",
            "priority": "medium",
            "requester_id": 999,
        },
    )

    assert response.status_code == 422
    assert response.json()["detail"]

    # Verify that no ticket was created.
    after = _get_tickets(client)

    assert after == before


# ST-T02 — FR-01 / AC-01-03
@pytest.mark.parametrize(
    "missing_field",
    [
        "title",
        "requester_id",
    ],
)
def test_st_t02_missing_required_field(client, missing_field):
    _create_sample_ticket(client)

    before = _get_tickets(client)

    payload = {
        "title": "Network connection problem",
        "description": "Network is unavailable",
        "category": "hardware",
        "priority": "medium",
        "requester_id": 1,
    }

    payload.pop(missing_field)

    response = client.post(
        "/tickets",
        json=payload,
    )

    assert response.status_code == 422
    assert response.json()["detail"]

    after = _get_tickets(client)

    assert after == before


# ST-T03 — FR-01 / AC-01-03 / NFR-03
@pytest.mark.parametrize(
    "field, invalid_value",
    [
        ("description", "a" * 2001),
        ("category", "invalid"),
        ("priority", "urgent"),
        ("unknown_field", "unexpected"),
        ("id", 999),
        ("status", "OPEN"),
        ("assignee_id", 2),
        ("created_at", "2026-01-01T12:00:00Z"),
        ("updated_at", "2026-01-01T12:00:00Z"),
    ],
    ids=[
        "description-too-long",
        "invalid-category",
        "invalid-priority",
        "unknown-field",
        "forbidden-id",
        "forbidden-status",
        "forbidden-assignee",
        "forbidden-created-at",
        "forbidden-updated-at",
    ],
)
def test_st_t03_invalid_and_forbidden_fields(
    client,
    field,
    invalid_value,
):
    _create_sample_ticket(client)

    before = _get_tickets(client)

    payload = {
        "title": "Software installation problem",
        "description": "Application cannot be installed",
        "category": "software",
        "priority": "medium",
        "requester_id": 1,
    }

    payload[field] = invalid_value

    response = client.post(
        "/tickets",
        json=payload,
    )

    assert response.status_code == 422
    assert response.json()["detail"]

    after = _get_tickets(client)

    assert after == before


# ST-T04 — FR-03 / FR-05
@pytest.mark.parametrize(
    "endpoint_suffix, payload",
    [
        (
            "",
            {"priority": "high"},
        ),
        (
            "/status",
            {"status": "IN_PROGRESS"},
        ),
    ],
    ids=[
        "update-missing-ticket",
        "update-status-missing-ticket",
    ],
)
def test_st_t04_update_nonexistent_ticket(
    client,
    endpoint_suffix,
    payload,
):
    _create_sample_ticket(client)

    before = _get_tickets(client)

    missing_id = 999

    assert all(
        ticket["id"] != missing_id
        for ticket in before
    )

    response = client.patch(
        f"/tickets/{missing_id}{endpoint_suffix}",
        json=payload,
    )

    assert response.status_code == 404
    assert response.json()["detail"]

    after = _get_tickets(client)

    assert after == before
