import os
import tempfile
from pathlib import Path

os.environ["DATABASE_URL"] = f"sqlite:///{Path(tempfile.gettempdir()) / 'fraudguard_test.db'}"

from fastapi.testclient import TestClient
import pytest

from app.db.database import Base, engine
from app.db.init_db import init_database
from app.main import app


@pytest.fixture()
def client() -> TestClient:
    Base.metadata.drop_all(bind=engine)
    init_database()
    with TestClient(app) as test_client:
        yield test_client


def test_health_check(client: TestClient) -> None:
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_score_transaction(client: TestClient) -> None:
    response = client.post(
        "/api/transactions/score",
        json={
            "amount": 1200,
            "merchant": "Apex Electronics",
            "merchant_category": "electronics",
            "transaction_hour": 2,
            "device_type": "new_mobile",
            "user_avg_amount": 120,
            "velocity_24h": 6,
            "is_new_device": True,
            "is_new_merchant": True,
            "previous_fraud_count": 1,
            "country": "US",
        },
    )
    assert response.status_code == 200
    assert response.json()["risk_level"] in {"low", "medium", "high"}


def test_run_investigation(client: TestClient) -> None:
    response = client.post(
        "/api/investigations/run",
        json={
            "transaction": {
                "transaction_id": "txn_test",
                "user_id": "user_test",
                "amount": 1200,
                "merchant": "Apex Electronics",
                "merchant_category": "electronics",
                "transaction_hour": 2,
                "device_type": "new_mobile",
                "user_avg_amount": 120,
                "velocity_24h": 6,
                "is_new_device": True,
                "is_new_merchant": True,
                "previous_fraud_count": 1,
                "country": "US",
            }
        },
    )
    assert response.status_code == 200
    payload = response.json()
    assert payload["transaction_id"] == "txn_test"
    assert payload["agent_outputs"]
    assert payload["report"]


def test_list_investigations_from_database(client: TestClient) -> None:
    response = client.get("/api/investigations")
    assert response.status_code == 200
    payload = response.json()
    assert len(payload) >= 1
    assert {"investigation_id", "transaction_id", "recommendation"}.issubset(payload[0].keys())


def test_analyst_action_is_recorded(client: TestClient) -> None:
    response = client.post(
        "/api/cases/txn_test/block",
        json={"notes": "Confirmed suspicious activity in test."},
    )
    assert response.status_code == 200
    payload = response.json()
    assert payload["case_id"] == "txn_test"
    assert payload["action"] == "block"
    assert payload["status"] == "blocked"
