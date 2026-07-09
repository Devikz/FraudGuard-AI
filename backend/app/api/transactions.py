from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.transaction import FraudScoreResponse, TransactionRead, TransactionScoreRequest
from app.services.fraud_model_service import FraudModelService
from app.services.persistence_service import (
    get_transaction as get_persisted_transaction,
    list_transactions as list_persisted_transactions,
    save_fraud_score,
    transaction_to_schema,
    upsert_transaction,
)

router = APIRouter()
fraud_model = FraudModelService()


@router.get("", response_model=list[TransactionRead])
def list_transactions(db: Session = Depends(get_db)) -> list[TransactionRead]:
    return list_persisted_transactions(db)


@router.get("/{transaction_id}", response_model=TransactionRead)
def get_transaction(transaction_id: str, db: Session = Depends(get_db)) -> TransactionRead:
    transaction = get_persisted_transaction(db, transaction_id)
    if not transaction:
        raise HTTPException(status_code=404, detail="Transaction not found")
    return transaction_to_schema(transaction)


@router.post("/score", response_model=FraudScoreResponse)
def score_transaction(
    payload: TransactionScoreRequest,
    db: Session = Depends(get_db),
) -> FraudScoreResponse:
    score = fraud_model.score_transaction(payload)
    if payload.transaction_id:
        transaction = upsert_transaction(db, payload)
        save_fraud_score(db, transaction, score, payload.model_dump())
        db.commit()
    return score
