from __future__ import annotations

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, ConfigDict, Field


class TransactionFeatures(BaseModel):
    model_config = ConfigDict(extra="allow")

    amount: float = Field(default=0, ge=0)
    merchant_category: str = "unknown"
    transaction_hour: int = Field(default=12, ge=0, le=23)
    device_type: str = "unknown"
    user_avg_amount: float = Field(default=100.0, ge=0)
    velocity_24h: int = Field(default=1, ge=0)
    is_new_device: bool = False
    is_new_merchant: bool = False
    previous_fraud_count: int = Field(default=0, ge=0)
    country: str = "US"


class TransactionScoreRequest(TransactionFeatures):
    transaction_id: Optional[str] = None
    user_id: Optional[str] = None
    merchant: str = "Unknown Merchant"
    currency: str = "USD"


class FraudScoreResponse(BaseModel):
    fraud_probability: float
    risk_level: str
    model_version: str = "v1"


class TransactionRead(TransactionScoreRequest):
    transaction_id: str
    user_id: str
    status: str
    created_at: Optional[datetime] = None


class AgentFinding(BaseModel):
    agent_name: str
    risk_level: str
    summary: str
    evidence: list[str]
