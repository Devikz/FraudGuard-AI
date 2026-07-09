from __future__ import annotations

from datetime import datetime
from typing import Optional

from sqlalchemy import DateTime, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.database import Base


class AnalystFeedback(Base):
    __tablename__ = "analyst_feedback"

    id: Mapped[int] = mapped_column(primary_key=True, index=True)
    investigation_id: Mapped[Optional[int]] = mapped_column(ForeignKey("investigations.id"), nullable=True)
    analyst_id: Mapped[Optional[int]] = mapped_column(ForeignKey("users.id"), nullable=True)
    case_id: Mapped[str] = mapped_column(String(80), index=True)
    action: Mapped[str] = mapped_column(String(50))
    notes: Mapped[Optional[str]] = mapped_column(Text, nullable=True)
    created_at: Mapped[datetime] = mapped_column(DateTime, default=datetime.utcnow)

    investigation = relationship("Investigation", back_populates="feedback")
    analyst = relationship("User", back_populates="feedback")
