from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.schemas.feedback import AnalystActionRequest, AnalystActionResponse
from app.services.persistence_service import save_analyst_action

router = APIRouter()


def _record_action(
    db: Session,
    case_id: str,
    action: str,
    payload: AnalystActionRequest,
) -> AnalystActionResponse:
    return save_analyst_action(db, case_id, action, payload)


@router.post("/{case_id}/approve", response_model=AnalystActionResponse)
def approve_case(
    case_id: str,
    payload: AnalystActionRequest,
    db: Session = Depends(get_db),
) -> AnalystActionResponse:
    return _record_action(db, case_id, "approve", payload)


@router.post("/{case_id}/block", response_model=AnalystActionResponse)
def block_case(
    case_id: str,
    payload: AnalystActionRequest,
    db: Session = Depends(get_db),
) -> AnalystActionResponse:
    return _record_action(db, case_id, "block", payload)


@router.post("/{case_id}/verify", response_model=AnalystActionResponse)
def verify_case(
    case_id: str,
    payload: AnalystActionRequest,
    db: Session = Depends(get_db),
) -> AnalystActionResponse:
    return _record_action(db, case_id, "verify", payload)


@router.post("/{case_id}/escalate", response_model=AnalystActionResponse)
def escalate_case(
    case_id: str,
    payload: AnalystActionRequest,
    db: Session = Depends(get_db),
) -> AnalystActionResponse:
    return _record_action(db, case_id, "escalate", payload)
