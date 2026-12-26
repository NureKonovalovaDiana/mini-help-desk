import pytest
from fastapi.testclient import TestClient

from app.main import create_app


@pytest.mark.parametrize(
    ("mode", "source", "fallback"),
    [
        ("disabled", "rule_based", True),
        ("mock", "mock", False),
        ("agent", "mock", False),
    ],
)
def test_triage_modes(tmp_path, mode, source, fallback):
    application = create_app(
        db_path=tmp_path / "test.db",
        triage_mode=mode,
    )

    with TestClient(application) as client:
        created = client.post(
            "/tickets",
            json={
                "title": "Проблема входу",
                "description": (
                    "Користувач не може увійти "
                    "до облікового запису."
                ),
                "category": "software",
                "priority": "medium",
                "requester_id": 1,
            },
        )

        assert created.status_code == 201
        ticket_id = created.json()["id"]

        for _ in range(2):
            response = client.post(
                f"/tickets/{ticket_id}/triage"
            )

            assert response.status_code == 200

            result = response.json()

            assert result["source"] == source
            assert result["fallback_used"] == fallback
            assert result["needs_review"] is True
            assert result["suggestion"]["category"] == "account"

            if mode == "disabled":
                assert result["error_code"] == "disabled"
                assert result["retrieved_card_ids"] == []
            else:
                assert result["error_code"] is None
                assert "C-ACCOUNT" in result["retrieved_card_ids"]

            if mode == "agent":
                service = application.state.triage_service
                assert service.provider_calls == 2


def test_invalid_triage_mode(tmp_path):
    with pytest.raises(ValueError):
        create_app(
            db_path=tmp_path / "test.db",
            triage_mode="unknown",
        )
