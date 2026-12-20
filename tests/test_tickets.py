import pytest


def test_t01_create_ticket(client):
    response = client.post(
        "/tickets",
        json={
            "title": "Printer problem",
            "requester_id": 1,
        },
    )

    assert response.status_code == 201

    ticket = response.json()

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

    created = client.post(
        "/tickets",
        json={
            "title": "Network problem",
            "requester_id": 1,
        },
    )

    assert created.status_code == 201

    ticket = created.json()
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
