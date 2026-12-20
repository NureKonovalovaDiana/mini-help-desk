import pytest
from fastapi.testclient import TestClient

from app.main import create_app


@pytest.fixture
def client(tmp_path):
    db_path = tmp_path / "test.db"

    application = create_app(db_path)

    with TestClient(application) as test_client:
        yield test_client
