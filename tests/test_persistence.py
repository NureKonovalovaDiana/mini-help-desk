from fastapi.testclient import TestClient

from app.main import create_app


def test_t13_database_persistence(tmp_path):
    db_path = tmp_path / "persistence.db"

    with TestClient(create_app(db_path)) as client:
        response = client.post(
            "/tickets",
            json={
                "title": "Printer problem",
                "requester_id": 1,
                "priority": "high",
            },
        )

        assert response.status_code == 201
        ticket = response.json()
        ticket_id = ticket["id"]

        response = client.patch(
            f"/tickets/{ticket_id}",
            json={"assignee_id": 2},
        )

        assert response.status_code == 200
        ticket = response.json()

        response = client.post(
            f"/tickets/{ticket_id}/comments",
            json={
                "author_id": 2,
                "text": "Problem is being investigated",
            },
        )

        assert response.status_code == 201
        comment = response.json()

    with TestClient(create_app(db_path)) as client:
        response = client.get(f"/tickets/{ticket_id}")

        assert response.status_code == 200
        assert response.json() == ticket

        response = client.get(
            f"/tickets/{ticket_id}/comments"
        )

        assert response.status_code == 200
        assert response.json() == [comment]

        response = client.get("/users")

        assert response.status_code == 200
        assert len(response.json()) == 2
