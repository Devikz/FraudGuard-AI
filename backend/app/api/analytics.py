from fastapi import APIRouter, Depends
from sqlalchemy import func, select
from sqlalchemy.orm import Session

from app.db.database import get_db
from app.models import Investigation, Transaction

router = APIRouter()


@router.get("/summary")
def analytics_summary(db: Session = Depends(get_db)) -> dict:
    open_cases = db.scalar(
        select(func.count(Transaction.id)).where(
            Transaction.status.notin_(["approved", "blocked"])
        )
    ) or 0
    high_risk_transactions = db.scalar(
        select(func.count(Investigation.id)).where(Investigation.risk_level == "high")
    ) or 0
    blocked_amount = db.scalar(
        select(func.coalesce(func.sum(Transaction.amount), 0)).where(Transaction.status == "blocked")
    ) or 0
    average_fraud_score = db.scalar(
        select(func.coalesce(func.avg(Investigation.fraud_probability), 0))
    ) or 0

    return {
        "open_cases": int(open_cases),
        "high_risk_transactions": int(high_risk_transactions),
        "blocked_amount": round(float(blocked_amount), 2),
        "average_fraud_score": round(float(average_fraud_score), 2),
    }


@router.get("/model-performance")
def model_performance() -> dict:
    return {
        "model_version": "v1",
        "precision_placeholder": 0.84,
        "recall_placeholder": 0.78,
        "note": "Placeholder metrics until a labeled validation set is connected.",
    }


@router.get("/llm-cost")
def llm_cost() -> dict:
    return {
        "month_to_date_usd_placeholder": 37.42,
        "average_report_cost_usd_placeholder": 0.08,
        "note": "Replace with LangSmith/OpenAI usage data in production.",
    }
