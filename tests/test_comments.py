def create_sample_ticket(client):
    response = client.post(
        "/tickets",
        json={
            "title": "Network connection problem",
            "requester_id": 1,
        },
    )

    assert response.status_code == 201
    return response.json()


def test_t11_create_and_list_comments(client):
    ticket = create_sample_ticket(client)
    url = f"/tickets/{ticket['id']}/comments"

    response = client.get(url)

    assert response.status_code == 200
    assert response.json() == []

    response = client.post(
        url,
        json={
            "author_id": 2,
            "text": "  Problem is being investigated  ",
        },
    )

    assert response.status_code == 201

    comment = response.json()

    assert isinstance(comment["id"], int)
    assert comment["ticket_id"] == ticket["id"]
    assert comment["author_id"] == 2
    assert comment["text"] == "Problem is being investigated"
    assert comment["created_at"]

    response = client.get(url)

    assert response.status_code == 200
    assert response.json() == [comment]

    invalid_payloads = [
        {"author_id": 2, "text": ""},
        {"author_id": 2, "text": "   "},
        {"author_id": 2, "text": "a" * 1001},
        {"author_id": 999, "text": "Unknown author"},
    ]

    for payload in invalid_payloads:
        response = client.post(url, json=payload)

        assert response.status_code == 422

    assert client.get(url).json() == [comment]


def test_t12_missing_and_closed_ticket_comments(client):
    response = client.get("/tickets/999/comments")

    assert response.status_code == 404

    response = client.post(
        "/tickets/999/comments",
        json={
            "author_id": 1,
            "text": "Test comment",
        },
    )

    assert response.status_code == 404

    ticket = create_sample_ticket(client)
    ticket_url = f"/tickets/{ticket['id']}"

    response = client.patch(
        f"{ticket_url}/status",
        json={"status": "IN_PROGRESS"},
    )

    assert response.status_code == 200

    response = client.patch(
        f"{ticket_url}/status",
        json={"status": "CLOSED"},
    )

    assert response.status_code == 200
    assert response.json()["status"] == "CLOSED"

    response = client.post(
        f"{ticket_url}/comments",
        json={
            "author_id": 1,
            "text": "Thank you for resolving the problem",
        },
    )

    assert response.status_code == 201

    comment = response.json()

    response = client.get(f"{ticket_url}/comments")

    assert response.status_code == 200
    assert response.json() == [comment]
    assert client.get(ticket_url).json()["status"] == "CLOSED"
