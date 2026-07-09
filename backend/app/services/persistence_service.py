from __future__ import annotations

from datetime import datetime
from typing import Iterable, Optional

from sqlalchemy import delete, select
from sqlalchemy.orm import Session, selectinload

from app.models import AgentOutput, AnalystFeedback, FraudScore, Investigation, Transaction
from app.schemas.feedback import AnalystActionRequest, AnalystActionResponse
from app.schemas.investigation import InvestigationResponse, RetrievedContext
from app.schemas.transaction import AgentFinding, FraudScoreResponse, TransactionRead, TransactionScoreRequest


ACTION_STATUS = {
    "approve": "approved",
    "block": "blocked",
    "verify": "verification_required",
    "escalate": "escalated",
}


def transaction_to_schema(transaction: Transaction) -> TransactionRead:
    return TransactionRead(
        transaction_id=transaction.transaction_id,
        user_id=transaction.user_id,
        amount=transaction.amount,
        merchant=transaction.merchant,
        merchant_category=transaction.merchant_category,
        currency=transaction.currency,
        country=transaction.country,
        device_type=transaction.device_type,
        transaction_hour=transaction.transaction_hour,
        user_avg_amount=transaction.user_avg_amount,
        velocity_24h=transaction.velocity_24h,
        is_new_device=transaction.is_new_device,
        is_new_merchant=transaction.is_new_merchant,
        previous_fraud_count=transaction.previous_fraud_count,
        status=transaction.status,
        created_at=transaction.created_at,
    )


def transaction_to_score_request(transaction: Transaction) -> TransactionScoreRequest:
    return TransactionScoreRequest(
        transaction_id=transaction.transaction_id,
        user_id=transaction.user_id,
        amount=transaction.amount,
        merchant=transaction.merchant,
        merchant_category=transaction.merchant_category,
        currency=transaction.currency,
        country=transaction.country,
        device_type=transaction.device_type,
        transaction_hour=transaction.transaction_hour,
        user_avg_amount=transaction.user_avg_amount,
        velocity_24h=transaction.velocity_24h,
        is_new_device=transaction.is_new_device,
        is_new_merchant=transaction.is_new_merchant,
        previous_fraud_count=transaction.previous_fraud_count,
    )


def list_transactions(db: Session) -> list[TransactionRead]:
    transactions = db.scalars(select(Transaction).order_by(Transaction.created_at.desc())).all()
    return [transaction_to_schema(item) for item in transactions]


def get_transaction(db: Session, transaction_id: str) -> Optional[Transaction]:
    return db.scalar(select(Transaction).where(Transaction.transaction_id == transaction_id))


def upsert_transaction(db: Session, payload: TransactionScoreRequest) -> Transaction:
    public_id = payload.transaction_id or f"txn_{datetime.utcnow().strftime('%Y%m%d%H%M%S%f')}"
    transaction = get_transaction(db, public_id)
    if not transaction:
        transaction = Transaction(transaction_id=public_id, user_id=payload.user_id or "unknown_user")
        db.add(transaction)

    transaction.user_id = payload.user_id or transaction.user_id
    transaction.amount = payload.amount
    transaction.merchant = payload.merchant
    transaction.merchant_category = payload.merchant_category
    transaction.currency = payload.currency
    transaction.country = payload.country
    transaction.device_type = payload.device_type
    transaction.transaction_hour = payload.transaction_hour
    transaction.user_avg_amount = payload.user_avg_amount
    transaction.velocity_24h = payload.velocity_24h
    transaction.is_new_device = payload.is_new_device
    transaction.is_new_merchant = payload.is_new_merchant
    transaction.previous_fraud_count = payload.previous_fraud_count
    if transaction.status in {"approved", "blocked", "verification_required", "escalated"}:
        transaction.status = "reopened"

    db.flush()
    return transaction


def save_fraud_score(
    db: Session,
    transaction: Transaction,
    score: FraudScoreResponse,
    feature_snapshot: dict,
) -> FraudScore:
    fraud_score = FraudScore(
        transaction_id=transaction.id,
        fraud_probability=score.fraud_probability,
        risk_level=score.risk_level,
        model_version=score.model_version,
        feature_snapshot=feature_snapshot,
    )
    db.add(fraud_score)
    db.flush()
    return fraud_score


def save_investigation(
    db: Session,
    transaction: Transaction,
    score: FraudScoreResponse,
    agent_outputs: list[AgentFinding],
    retrieved_context: list[RetrievedContext],
    recommendation: str,
    report: str,
    trace_id: Optional[str],
) -> InvestigationResponse:
    investigation_id = f"inv_{transaction.transaction_id}"
    investigation = db.scalar(
        select(Investigation).where(Investigation.investigation_id == investigation_id)
    )
    if not investigation:
        investigation = Investigation(investigation_id=investigation_id, transaction_id=transaction.id)
        db.add(investigation)
    else:
        db.execute(delete(AgentOutput).where(AgentOutput.investigation_id == investigation.id))

    investigation.transaction_id = transaction.id
    investigation.fraud_probability = score.fraud_probability
    investigation.risk_level = score.risk_level
    investigation.recommendation = recommendation
    investigation.report = report
    investigation.retrieved_context = [item.model_dump() for item in retrieved_context]
    investigation.trace_id = trace_id
    investigation.status = "open"
    transaction.status = "open"
    db.flush()

    for output in agent_outputs:
        db.add(
            AgentOutput(
                investigation_id=investigation.id,
                agent_name=output.agent_name,
                risk_level=output.risk_level,
                summary=output.summary,
                evidence=output.evidence,
            )
        )

    db.commit()
    db.refresh(investigation)
    return investigation_to_schema(db, investigation.investigation_id)


def investigation_to_schema(db: Session, investigation_id: str) -> InvestigationResponse:
    investigation = db.scalar(
        select(Investigation)
        .options(selectinload(Investigation.agent_outputs), selectinload(Investigation.transaction))
        .where(Investigation.investigation_id == investigation_id)
    )
    if not investigation:
        raise ValueError("Investigation not found")

    latest_score = db.scalar(
        select(FraudScore)
        .where(FraudScore.transaction_id == investigation.transaction_id)
        .order_by(FraudScore.created_at.desc(), FraudScore.id.desc())
    )
    score = FraudScoreResponse(
        fraud_probability=investigation.fraud_probability,
        risk_level=investigation.risk_level,
        model_version=latest_score.model_version if latest_score else "v1",
    )
    return InvestigationResponse(
        investigation_id=investigation.investigation_id,
        transaction_id=investigation.transaction.transaction_id,
        fraud_probability=investigation.fraud_probability,
        risk_level=investigation.risk_level,
        recommendation=investigation.recommendation,
        agent_outputs=[
            AgentFinding(
                agent_name=item.agent_name,
                risk_level=item.risk_level,
                summary=item.summary,
                evidence=list(item.evidence or []),
            )
            for item in sorted(investigation.agent_outputs, key=lambda output: output.id)
        ],
        retrieved_context=[
            RetrievedContext(**item) for item in list(investigation.retrieved_context or [])
        ],
        report=investigation.report,
        trace_id=investigation.trace_id,
        score=score,
    )


def list_investigations(db: Session) -> list[InvestigationResponse]:
    rows = db.scalars(select(Investigation).order_by(Investigation.created_at.desc())).all()
    return [investigation_to_schema(db, row.investigation_id) for row in rows]


def latest_investigation_for_case(db: Session, case_id: str) -> Optional[Investigation]:
    return db.scalar(
        select(Investigation)
        .join(Transaction)
        .where(Transaction.transaction_id == case_id)
        .order_by(Investigation.created_at.desc())
    )


def save_analyst_action(
    db: Session,
    case_id: str,
    action: str,
    payload: AnalystActionRequest,
) -> AnalystActionResponse:
    status = ACTION_STATUS[action]
    investigation = latest_investigation_for_case(db, case_id)
    transaction = get_transaction(db, case_id)

    feedback = AnalystFeedback(
        investigation_id=investigation.id if investigation else None,
        analyst_id=None,
        case_id=case_id,
        action=action,
        notes=payload.notes,
    )
    db.add(feedback)

    if investigation:
        investigation.status = status
    if transaction:
        transaction.status = status

    db.commit()
    db.refresh(feedback)
    return AnalystActionResponse(
        case_id=case_id,
        action=action,
        status=status,
        notes=payload.notes,
        created_at=feedback.created_at,
    )


def investigation_ids_for_transactions(db: Session, transactions: Iterable[Transaction]) -> set[str]:
    ids = [item.id for item in transactions]
    if not ids:
        return set()
    existing = db.scalars(select(Investigation).where(Investigation.transaction_id.in_(ids))).all()
    return {item.investigation_id for item in existing}
