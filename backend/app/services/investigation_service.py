from uuid import uuid4
from typing import Optional

from sqlalchemy.orm import Session

from app.agents.orchestrator import AgentOrchestrator
from app.rag.retriever import ContextRetriever
from app.schemas.investigation import InvestigationRequest, InvestigationResponse
from app.services.fraud_model_service import FraudModelService
from app.services.openai_report_service import OpenAIReportService
from app.services.persistence_service import save_fraud_score, save_investigation, upsert_transaction
from app.services.tracing_service import TracingService


class InvestigationService:
    def __init__(self) -> None:
        self.fraud_model = FraudModelService()
        self.retriever = ContextRetriever()
        self.orchestrator = AgentOrchestrator()
        self.report_service = OpenAIReportService()
        self.tracing = TracingService()

    def run(self, request: InvestigationRequest, db: Optional[Session] = None) -> InvestigationResponse:
        transaction = request.transaction
        transaction_id = transaction.transaction_id or f"txn_{uuid4().hex[:8]}"
        trace = self.tracing.start_investigation(transaction_id)

        with trace.step(
            "fraud_scoring",
            "tool",
            inputs={"transaction_id": transaction_id},
            metadata={"transaction_id": transaction_id},
        ) as finish_scoring:
            score = self.fraud_model.score_transaction(transaction)
            finish_scoring(
                outputs={
                    "risk_level": score.risk_level,
                    "fraud_probability": score.fraud_probability,
                    "model_version": score.model_version,
                }
            )

        with trace.step(
            "rag_retrieval",
            "retriever",
            inputs={"transaction_id": transaction_id},
            metadata={"transaction_id": transaction_id},
        ) as finish_retrieval:
            retrieved_context = self.retriever.retrieve(transaction, score)
            finish_retrieval(outputs={"retrieved_count": len(retrieved_context)})

        with trace.step(
            "agent_workflow",
            "chain",
            inputs={"transaction_id": transaction_id},
            metadata={"transaction_id": transaction_id},
        ) as finish_agents:
            agent_outputs, recommendation = self.orchestrator.run(transaction, score, retrieved_context)
            finish_agents(
                outputs={
                    "agent_count": len(agent_outputs),
                    "recommendation": recommendation,
                }
            )

        with trace.step(
            "openai_report_generation",
            "llm",
            inputs={"transaction_id": transaction_id},
            metadata={"transaction_id": transaction_id},
        ) as finish_report:
            report = self.report_service.generate_report(
                transaction=transaction,
                score=score,
                agent_outputs=agent_outputs,
                retrieved_context=retrieved_context,
                recommendation=recommendation,
            )
            finish_report(
                outputs={
                    "report_generated": True,
                    "used_openai": self.report_service.settings.openai_configured,
                }
            )

        trace.finish(
            metadata={
                "transaction_id": transaction_id,
                "risk_level": score.risk_level,
                "recommendation": recommendation,
                "retrieved_count": len(retrieved_context),
                "model_version": score.model_version,
            },
            outputs={
                "transaction_id": transaction_id,
                "risk_level": score.risk_level,
                "recommendation": recommendation,
                "retrieved_count": len(retrieved_context),
            },
        )
        trace_id = trace.trace_id

        if db:
            persisted_transaction = upsert_transaction(
                db,
                transaction.model_copy(update={"transaction_id": transaction_id}),
            )
            save_fraud_score(db, persisted_transaction, score, transaction.model_dump())
            return save_investigation(
                db=db,
                transaction=persisted_transaction,
                score=score,
                agent_outputs=agent_outputs,
                retrieved_context=retrieved_context,
                recommendation=recommendation,
                report=report,
                trace_id=trace_id,
            )

        return InvestigationResponse(
            investigation_id=f"inv_{transaction_id}",
            transaction_id=transaction_id,
            fraud_probability=score.fraud_probability,
            risk_level=score.risk_level,
            recommendation=recommendation,
            agent_outputs=agent_outputs,
            retrieved_context=retrieved_context,
            report=report,
            trace_id=trace_id,
            score=score,
        )
