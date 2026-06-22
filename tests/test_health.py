from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_endpoint_reports_ok_status() -> None:
    response = client.get("/api/v1/health")

    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_health_endpoint_reports_model_ready() -> None:
    response = client.get("/api/v1/health")

    assert response.json()["model_ready"] is True
