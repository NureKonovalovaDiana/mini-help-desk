from app.services import matches_priority, matches_status


def test_matches_status():
    ticket = {"status": "OPEN"}

    assert matches_status(ticket, None) is True
    assert matches_status(ticket, "OPEN") is True
    assert matches_status(ticket, "CLOSED") is False
    assert matches_status(ticket, "IN_PROGRESS") is False


def test_matches_priority():
    ticket = {"priority": "medium"}

    assert matches_priority(ticket, None) is True
    assert matches_priority(ticket, "medium") is True
    assert matches_priority(ticket, "low") is False
    assert matches_priority(ticket, "high") is False


def create_ticket(client, title, priority="medium"):
    response = client.post(
        "/tickets",
        json={
            "title": title,
            "priority": priority,
            "requester_id": 1,
        },
    )

    assert response.status_code == 201
    return response.json()


def test_t04_filter_by_status(client):
    ticket = create_ticket(client, "Printer problem")

    response = client.get(
        "/tickets",
        params={"status": "OPEN"},
    )

    assert response.status_code == 200
    assert response.json() == [ticket]

    response = client.get(
        "/tickets",
        params={"status": "CLOSED"},
    )

    assert response.status_code == 200
    assert response.json() == []

    response = client.get(
        "/tickets",
        params={"status": "INVALID"},
    )

    assert response.status_code == 422


def test_t05_filter_by_priority(client):
    high_ticket = create_ticket(
        client, "Network problem", "high"
    )

    create_ticket(client, "Software problem", "low")

    response = client.get(
        "/tickets",
        params={"priority": "high"},
    )

    assert response.status_code == 200
    assert response.json() == [high_ticket]

    response = client.get(
        "/tickets",
        params={"priority": "invalid"},
    )

    assert response.status_code == 422


def test_t06_combined_filters(client):
    expected = create_ticket(
        client, "Printer problem", "high"
    )

    create_ticket(client, "Software problem", "medium")

    another = create_ticket(
        client, "Network problem", "high"
    )

    response = client.patch(
        f"/tickets/{another['id']}/status",
        json={"status": "IN_PROGRESS"},
    )

    assert response.status_code == 200

    response = client.get(
        "/tickets",
        params={
            "status": "OPEN",
            "priority": "high",
        },
    )

    assert response.status_code == 200
    assert response.json() == [expected]

    response = client.get(
        "/tickets",
        params={
            "status": "CLOSED",
            "priority": "high",
        },
    )

    assert response.status_code == 200
    assert response.json() == []
