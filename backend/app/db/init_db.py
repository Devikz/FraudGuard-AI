from sqlalchemy import select
from sqlalchemy.orm import Session

from app.db.database import Base, SessionLocal, engine
from app.models import Transaction
from app.services.mock_data import get_mock_transactions


def init_database() -> None:
    """Create local tables and seed starter transactions.

    This keeps the app functional with the SQLite fallback while remaining
    compatible with PostgreSQL/Supabase through the same SQLAlchemy models.
    """

    Base.metadata.create_all(bind=engine)
    with SessionLocal() as db:
        seed_transactions(db)


def seed_transactions(db: Session) -> None:
    existing = db.scalar(select(Transaction).limit(1))
    if existing:
        return

    for item in get_mock_transactions():
        db.add(
            Transaction(
                transaction_id=item.transaction_id,
                user_id=item.user_id,
                amount=item.amount,
                merchant=item.merchant,
                merchant_category=item.merchant_category,
                currency=item.currency,
                country=item.country,
                device_type=item.device_type,
                transaction_hour=item.transaction_hour,
                user_avg_amount=item.user_avg_amount,
                velocity_24h=item.velocity_24h,
                is_new_device=item.is_new_device,
                is_new_merchant=item.is_new_merchant,
                previous_fraud_count=item.previous_fraud_count,
                status=item.status,
            )
        )
    db.commit()
