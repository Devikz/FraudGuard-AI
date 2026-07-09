from __future__ import annotations

from datetime import datetime
from typing import Optional

from sqlalchemy import DateTime, Float, ForeignKey, JSON, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.database import Base


class Investigation(Base):
    __tablename__ = "investigations"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    investigation_id: Mapped[str] = mapped_column(String(80), unique=True, index=True)
    transaction_id: Mapped[int] = mapped_column(ForeignKey("transactions.id"), index=True)
    fraud_probability: Mapped[float] = mapped_column(Float)
    risk_level: Mapped[str] = mapped_column(String(50))
    recommendation: Mapped[str] = mapped_column(String(80))
    report: Mapped[str] = mapped_column(Text)
    retrieved_context: Mapped[list] = mapped_column(JSON, default=list)
    trace_id: Mapped[Optional[str]] = mapped_column(String(255), nullable=True)
    status: Mapped[str] = mapped_column(String(50), default="open")
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    transaction = relationship("Transaction", back_populates="investigations")
    agent_outputs = relationship("AgentOutput", back_populates="investigation")
    feedback = relationship("AnalystFeedback", back_populates="investigation")
