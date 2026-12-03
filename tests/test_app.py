
import pytest
from app.main import app


@pytest.fixture
def client():
    app.config["TESTING"] = True

    with app.test_client() as client:
        yield client


def test_health_endpoint(client):
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json["status"] == "healthy"


def test_get_todos(client):
    response = client.get("/todos")
    assert response.status_code == 200
    assert isinstance(response.json, list)


def test_create_todo(client):
    response = client.post(
        "/todos",
        json={"title": "Complete ESOF401 assignment"}
    )
    assert response.status_code == 201
    assert response.json["title"] == "Complete ESOF401 assignment"


def test_invalid_todo(client):
    response = client.post("/todos", json={})
    assert response.status_code == 400


def test_metrics_endpoint(client):
    response = client.get("/metrics")
    assert response.status_code == 200
    assert b"http_requests_total" in response.data
