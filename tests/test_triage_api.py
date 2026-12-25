import json

import pytest

from app.triage_provider import MockLLM
from app.triage_service import TriageService

VALID = {
    "category": "frontend",
    "priority": "low",
    "summary": "Зміщення іконки інтерфейсу.",
}


@pytest.fixture
def ticket_id(client):
    response = client.post(
        "/tickets",
        json={
            "title": "Зміщення іконки",
            "description": (
                "Іконка зміщена на один піксель. "
                "Усі дії працюють."
            ),
            "category": "software",
            "priority": "low",
            "requester_id": 1,
        },
    )

    assert response.status_code == 201
    return response.json()["id"]


def configure_provider(client, responses, enabled=True):
    provider = MockLLM(responses)
    client.app.state.triage_service = TriageService(
        provider,
        enabled=enabled,
    )
    return provider


def test_triage_api_success(client, ticket_id):
    provider = configure_provider(
        client, [json.dumps(VALID)]
    )

    response = client.post(
        f"/tickets/{ticket_id}/triage"
    )

    assert response.status_code == 200
    data = response.json()

    assert data["ticket_id"] == ticket_id
    assert data["suggestion"] == VALID
    assert data["source"] == "mock"
    assert data["fallback_used"] is False
    assert data["error_code"] is None
    assert data["needs_review"] is True
    assert provider.calls == 1


def test_triage_api_not_found(client):
    provider = configure_provider(
        client, [json.dumps(VALID)]
    )

    response = client.post("/tickets/99999/triage")

    assert response.status_code == 404
    assert response.json()["detail"] == "Ticket not found"
    assert provider.calls == 0
    assert provider.prompts == []


def test_triage_api_disabled(client, ticket_id):
    provider = configure_provider(
        client,
        [json.dumps(VALID)],
        enabled=False,
    )

    response = client.post(
        f"/tickets/{ticket_id}/triage"
    )

    assert response.status_code == 200
    data = response.json()

    assert data["source"] == "rule_based"
    assert data["fallback_used"] is True
    assert data["error_code"] == "disabled"
    assert data["retrieved_card_ids"] == []
    assert data["needs_review"] is True
    assert provider.calls == 0


@pytest.mark.parametrize(
    ("raw", "enabled", "expected_error"),
    [
        (json.dumps(VALID), True, None),
        ("invalid JSON", True, "invalid_output"),
        (TimeoutError(), True, "timeout"),
        (json.dumps(VALID), False, "disabled"),
    ],
)
def test_triage_api_does_not_modify_data(
    client,
    ticket_id,
    raw,
    enabled,
    expected_error,
):
    comment_response = client.post(
        f"/tickets/{ticket_id}/comments",
        json={
            "author_id": 1,
            "text": "Тестовий коментар",
        },
    )

    assert comment_response.status_code == 201

    ticket_before = client.get(
        f"/tickets/{ticket_id}"
    ).json()

    comments_before = client.get(
        f"/tickets/{ticket_id}/comments"
    ).json()

    provider = configure_provider(
        client, [raw], enabled=enabled
    )

    response = client.post(
        f"/tickets/{ticket_id}/triage"
    )

    assert response.status_code == 200
    assert response.json()["error_code"] == expected_error
    assert response.json()["needs_review"] is True
    assert provider.calls == (1 if enabled else 0)

    ticket_after = client.get(
        f"/tickets/{ticket_id}"
    ).json()

    comments_after = client.get(
        f"/tickets/{ticket_id}/comments"
    ).json()

    assert ticket_before == ticket_after
    assert comments_before == comments_after
