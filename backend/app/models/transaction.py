from datetime import datetime

from sqlalchemy import DateTime, Float, Integer, JSON, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.database import Base


class Transaction(Base):
    __tablename__ = "transactions"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    transaction_id: Mapped[str] = mapped_column(String(80), unique=True, index=True)
    user_id: Mapped[str] = mapped_column(String(80), index=True)
    amount: Mapped[float] = mapped_column(Float)
    merchant: Mapped[str] = mapped_column(String(255))
    merchant_category: Mapped[str] = mapped_column(String(120))
    currency: Mapped[str] = mapped_column(String(10), default="USD")
    country: Mapped[str] = mapped_column(String(80))
    device_type: Mapped[str] = mapped_column(String(80))
    transaction_hour: Mapped[int] = mapped_column(Integer)
    user_avg_amount: Mapped[float] = mapped_column(Float, default=100.0)
    velocity_24h: Mapped[int] = mapped_column(Integer, default=1)
    is_new_device: Mapped[bool] = mapped_column(default=False)
    is_new_merchant: Mapped[bool] = mapped_column(default=False)
    previous_fraud_count: Mapped[int] = mapped_column(Integer, default=0)
    status: Mapped[str] = mapped_column(String(50), default="open")
    metadata_json: Mapped[dict] = mapped_column(JSON, default=dict)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    fraud_scores = relationship("FraudScore", back_populates="transaction")
    investigations = relationship("Investigation", back_populates="transaction")
