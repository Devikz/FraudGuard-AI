from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models import Transaction
from app.schemas.investigation import InvestigationRequest, InvestigationResponse
from app.services.investigation_service import InvestigationService
from app.services.persistence_service import (
    investigation_to_schema,
    list_investigations as list_persisted_investigations,
    transaction_to_score_request,
)

router = APIRouter()
investigation_service = InvestigationService()


def _ensure_seed_investigations(db: Session) -> None:
    transactions = db.scalars(select(Transaction).order_by(Transaction.created_at.desc())).all()
    existing = {item.transaction_id for item in list_persisted_investigations(db)}
    for transaction in transactions:
        if transaction.transaction_id not in existing:
            investigation_service.run(
                InvestigationRequest(transaction=transaction_to_score_request(transaction)),
                db=db,
            )


@router.get("", response_model=list[InvestigationResponse])
def list_investigations(db: Session = Depends(get_db)) -> list[InvestigationResponse]:
    _ensure_seed_investigations(db)
    return list_persisted_investigations(db)


@router.get("/{investigation_id}", response_model=InvestigationResponse)
def get_investigation(
    investigation_id: str,
    db: Session = Depends(get_db),
) -> InvestigationResponse:
    try:
        return investigation_to_schema(db, investigation_id)
    except ValueError:
        transaction_id = investigation_id.removeprefix("inv_")
        transaction = db.scalar(select(Transaction).where(Transaction.transaction_id == transaction_id))
        if transaction:
            return investigation_service.run(
                InvestigationRequest(transaction=transaction_to_score_request(transaction)),
                db=db,
            )
        raise HTTPException(status_code=404, detail="Investigation not found")


@router.post("/run", response_model=InvestigationResponse)
def run_investigation(
    payload: InvestigationRequest,
    db: Session = Depends(get_db),
) -> InvestigationResponse:
    return investigation_service.run(payload, db=db)
