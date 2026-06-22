from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_root_serves_frontend_index() -> None:
    response = client.get("/")

    assert response.status_code == 200
    assert "Estimador de Sal" in response.text


def test_root_serves_app_js() -> None:
    response = client.get("/app.js")

    assert response.status_code == 200
    assert "predictions/salary" in response.text
