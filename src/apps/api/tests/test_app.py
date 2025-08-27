import pytest
from api.app import app
from fastapi.testclient import TestClient


@pytest.fixture
def client() -> TestClient:
    return TestClient(app)


def test_get_users_returns_results(client: TestClient) -> None:
    response = client.get("/users")
    assert response.status_code == 200
    assert len(response.json()) > 0


def test_get_movies_returns_results(client: TestClient) -> None:
    response = client.get("/movies")
    assert response.status_code == 200
    assert len(response.json()) > 0


def test_get_sum_returns_results(client: TestClient) -> None:
    response = client.get("/sum")
    assert response.status_code == 200
    assert response.text == "6"
