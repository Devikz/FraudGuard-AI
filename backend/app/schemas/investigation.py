from __future__ import annotations

from typing import Optional

from pydantic import BaseModel

from app.schemas.transaction import AgentFinding, FraudScoreResponse, TransactionScoreRequest


class RetrievedContext(BaseModel):
    source: str
    collection: str
    content: str
    score: Optional[float] = None


class InvestigationRequest(BaseModel):
    transaction: TransactionScoreRequest


class InvestigationResponse(BaseModel):
    investigation_id: str
    transaction_id: str
    fraud_probability: float
    risk_level: str
    recommendation: str
    agent_outputs: list[AgentFinding]
    retrieved_context: list[RetrievedContext]
    report: str
    trace_id: Optional[str] = None
    score: FraudScoreResponse
