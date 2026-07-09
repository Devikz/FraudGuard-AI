from __future__ import annotations

from datetime import datetime, timedelta
from typing import Optional

from app.schemas.investigation import InvestigationResponse, RetrievedContext
from app.schemas.transaction import AgentFinding, TransactionRead


def get_mock_transactions() -> list[TransactionRead]:
    now = datetime.utcnow()
    return [
        TransactionRead(
            transaction_id="txn_001",
            user_id="user_1042",
            amount=1849.99,
            merchant="Apex Electronics",
            merchant_category="electronics",
            transaction_hour=2,
            device_type="new_mobile",
            user_avg_amount=210.0,
            velocity_24h=7,
            is_new_device=True,
            is_new_merchant=True,
            previous_fraud_count=1,
            country="US",
            currency="USD",
            status="open",
            created_at=now - timedelta(minutes=18),
        ),
        TransactionRead(
            transaction_id="txn_002",
            user_id="user_7190",
            amount=89.45,
            merchant="Green Market",
            merchant_category="grocery",
            transaction_hour=18,
            device_type="known_mobile",
            user_avg_amount=74.0,
            velocity_24h=2,
            is_new_device=False,
            is_new_merchant=False,
            previous_fraud_count=0,
            country="US",
            currency="USD",
            status="review",
            created_at=now - timedelta(hours=1, minutes=12),
        ),
        TransactionRead(
            transaction_id="txn_003",
            user_id="user_5581",
            amount=1320.0,
            merchant="Global Travel Hub",
            merchant_category="travel",
            transaction_hour=23,
            device_type="web",
            user_avg_amount=145.0,
            velocity_24h=5,
            is_new_device=False,
            is_new_merchant=True,
            previous_fraud_count=0,
            country="GB",
            currency="USD",
            status="open",
            created_at=now - timedelta(hours=2, minutes=4),
        ),
    ]


def find_mock_transaction(transaction_id: str) -> Optional[TransactionRead]:
    return next((txn for txn in get_mock_transactions() if txn.transaction_id == transaction_id), None)


def get_mock_investigations() -> list[InvestigationResponse]:
    txn = get_mock_transactions()[0]
    return [
        InvestigationResponse(
            investigation_id="inv_txn_001",
            transaction_id=txn.transaction_id,
            fraud_probability=0.91,
            risk_level="high",
            recommendation="BLOCK_AND_VERIFY",
            score={"fraud_probability": 0.91, "risk_level": "high", "model_version": "v1"},
            agent_outputs=[
                AgentFinding(
                    agent_name="Transaction Agent",
                    risk_level="high",
                    summary="Amount and velocity are both elevated.",
                    evidence=["Amount is more than 8x user average.", "Seven transactions in 24 hours."],
                )
            ],
            retrieved_context=[
                RetrievedContext(
                    source="historical_fraud_cases.md",
                    collection="fraud_cases",
                    content="Prior electronics fraud cases often involved new devices and high-velocity purchases.",
                    score=0.82,
                )
            ],
            report="This case is high risk due to amount anomaly, new-device activity, and similar historical fraud patterns.",
            trace_id="demo-trace-inv-txn-001",
        )
    ]
