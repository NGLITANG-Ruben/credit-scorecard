"""Automated tests for the web portal and the API."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / "app"))
from app import app

VALID = {"status": 4, "credit_history": 4, "purpose": 2, "amount": 2000,
         "duration": 12, "savings": 5, "property": 4, "employment_duration": 5,
         "other_installment_plans": 3, "housing": 3}

client = app.test_client()

def test_home_page():
    assert client.get("/").status_code == 200

def test_valid_application():
    response = client.post("/api/v1/score", json=VALID)
    data = response.get_json()
    assert response.status_code == 200
    assert data["score"] == sum(data["points"].values())
    assert 0 <= data["pd"] <= 1
    assert data["decision"] in {"Accept", "Review", "Reject"}

def test_invalid_value_is_refused():
    response = client.post("/api/v1/score", json={**VALID, "status": 99})
    assert response.status_code == 400

def test_missing_fields_are_refused():
    response = client.post("/api/v1/score", json={})
    assert response.status_code == 400