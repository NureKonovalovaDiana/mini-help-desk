import pytest


def create_sample_ticket(client):
    response = client.post(
        "/tickets",
        json={
            "title": "Printer problem",
            "requester_id": 1,
        },
    )

    assert response.status_code == 201
    return response.json()


def test_t01_create_ticket(client):
    ticket = create_sample_ticket(client)

    assert isinstance(ticket["id"], int)
    assert ticket["title"] == "Printer problem"
    assert ticket["status"] == "OPEN"
    assert ticket["priority"] == "medium"
    assert ticket["description"] == ""
    assert ticket["category"] == "other"
    assert ticket["assignee_id"] is None


@pytest.mark.parametrize(
    "title, expected_status",
    [
        ("ab", 422),
        ("abc", 201),
        ("a" * 120, 201),
        ("a" * 121, 422),
        ("  abc  ", 201),
        ("   ", 422),
    ],
)
def test_t02_title_validation(client, title, expected_status):
    response = client.post(
        "/tickets",
        json={
            "title": title,
            "requester_id": 1,
        },
    )

    assert response.status_code == expected_status

    if expected_status == 201:
        assert response.json()["title"] == title.strip()


def test_t03_list_and_get_ticket(client):
    response = client.get("/tickets")

    assert response.status_code == 200
    assert response.json() == []

    ticket = create_sample_ticket(client)
    ticket_id = ticket["id"]

    response = client.get("/tickets")

    assert response.status_code == 200
    assert response.json() == [ticket]

    response = client.get(f"/tickets/{ticket_id}")

    assert response.status_code == 200
    assert response.json() == ticket

    response = client.get("/tickets/999")

    assert response.status_code == 404
    assert response.json()["detail"] == "Ticket not found"


def test_t07_partial_update(client):
    ticket = create_sample_ticket(client)
    url = f"/tickets/{ticket['id']}"

    response = client.patch(
        url,
        json={"title": "Updated printer problem"},
    )

    assert response.status_code == 200

    updated = response.json()

    assert updated["title"] == "Updated printer problem"
    assert updated["priority"] == ticket["priority"]
    assert updated["status"] == ticket["status"]
    assert updated["description"] == ticket["description"]
    assert updated["category"] == ticket["category"]

    for payload in [
        {"title": None},
        {"priority": None},
        {"title": "Valid title", "priority": "invalid"},
    ]:
        response = client.patch(url, json=payload)

        assert response.status_code == 422
        assert client.get(url).json() == updated


def test_t08_assign_and_unassign(client):
    ticket = create_sample_ticket(client)
    url = f"/tickets/{ticket['id']}"

    response = client.patch(
        url,
        json={"assignee_id": 2},
    )

    assert response.status_code == 200
    assert response.json()["assignee_id"] == 2

    response = client.patch(
        url,
        json={"assignee_id": None},
    )

    assert response.status_code == 200
    assert response.json()["assignee_id"] is None

    for assignee_id in [999, 1]:
        response = client.patch(
            url,
            json={"assignee_id": assignee_id},
        )

        assert response.status_code == 422
        assert client.get(url).json()["assignee_id"] is None


def test_t09_allowed_status_transitions(client):
    ticket = create_sample_ticket(client)
    url = f"/tickets/{ticket['id']}/status"

    response = client.patch(
        url,
        json={"status": "IN_PROGRESS"},
    )

    assert response.status_code == 200
    assert response.json()["status"] == "IN_PROGRESS"

    response = client.patch(
        url,
        json={"status": "CLOSED"},
    )

    assert response.status_code == 200

    closed_ticket = response.json()

    assert closed_ticket["status"] == "CLOSED"

    response = client.patch(
        url,
        json={"status": "CLOSED"},
    )

    assert response.status_code == 200
    assert response.json() == closed_ticket


def test_t10_forbidden_status_transition(client):
    ticket = create_sample_ticket(client)
    ticket_url = f"/tickets/{ticket['id']}"
    status_url = f"{ticket_url}/status"

    response = client.patch(
        status_url,
        json={"status": "IN_PROGRESS"},
    )

    assert response.status_code == 200

    response = client.patch(
        status_url,
        json={"status": "CLOSED"},
    )

    assert response.status_code == 200

    closed_ticket = response.json()

    response = client.patch(
        status_url,
        json={"status": "OPEN"},
    )

    assert response.status_code == 409
    assert client.get(ticket_url).json() == closed_ticket


def test_t14_invalid_patch(client):
    ticket = create_sample_ticket(client)
    url = f"/tickets/{ticket['id']}"

    invalid_payloads = [
        {},
        {"unknown_field": "value"},
        {"status": "CLOSED"},
    ]

    for payload in invalid_payloads:
        response = client.patch(url, json=payload)

        assert response.status_code == 422
        assert client.get(url).json() == ticket
