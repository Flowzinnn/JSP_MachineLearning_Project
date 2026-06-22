import pytest
from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)

ENDPOINT = "/api/v1/predictions/salary"

VALID_PAYLOAD = {
    "job_title": "Data Scientist",
    "experience_years": 6,
    "education_level": "Master",
    "skills_count": 8,
    "industry": "Technology",
    "company_size": "Large",
    "location": "USA",
    "remote_work": "Hybrid",
    "certifications": 2,
}


def test_predict_salary_returns_estimated_salary() -> None:
    response = client.post(ENDPOINT, json=VALID_PAYLOAD)

    assert response.status_code == 200
    body = response.json()
    assert body["estimated_salary"] > 0
    assert body["currency"] == "BRL"
    assert body["model_name"] == "salary-regressor"


def test_predict_salary_is_deterministic_for_same_input() -> None:
    first = client.post(ENDPOINT, json=VALID_PAYLOAD).json()
    second = client.post(ENDPOINT, json=VALID_PAYLOAD).json()

    assert first["estimated_salary"] == second["estimated_salary"]


@pytest.mark.parametrize("missing_field", list(VALID_PAYLOAD.keys()))
def test_predict_salary_rejects_missing_required_field(missing_field: str) -> None:
    payload = {key: value for key, value in VALID_PAYLOAD.items() if key != missing_field}

    response = client.post(ENDPOINT, json=payload)

    assert response.status_code == 422


def test_predict_salary_rejects_invalid_numeric_type() -> None:
    payload = {**VALID_PAYLOAD, "experience_years": "not-a-number"}

    response = client.post(ENDPOINT, json=payload)

    assert response.status_code == 422


def test_predict_salary_rejects_negative_experience() -> None:
    payload = {**VALID_PAYLOAD, "experience_years": -1}

    response = client.post(ENDPOINT, json=payload)

    assert response.status_code == 422


def test_predict_salary_handles_unseen_category_gracefully() -> None:
    payload = {**VALID_PAYLOAD, "job_title": "Astronaut", "location": "Mars"}

    response = client.post(ENDPOINT, json=payload)

    assert response.status_code == 200
    assert response.json()["estimated_salary"] > 0


def test_predict_salary_rejects_get_method() -> None:
    response = client.get(ENDPOINT)

    assert response.status_code == 405
