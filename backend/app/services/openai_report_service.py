from app.core.config import get_settings
from app.schemas.investigation import RetrievedContext
from app.schemas.transaction import AgentFinding, FraudScoreResponse, TransactionScoreRequest


class OpenAIReportService:
    """Generates analyst-facing reports.

    OpenAI is used for explanation only. Model scoring and final evidence remain
    structured inputs from PyTorch, agents, and retrieval.
    """

    def __init__(self) -> None:
        self.settings = get_settings()

    def generate_report(
        self,
        transaction: TransactionScoreRequest,
        score: FraudScoreResponse,
        agent_outputs: list[AgentFinding],
        retrieved_context: list[RetrievedContext],
        recommendation: str,
    ) -> str:
        if not self.settings.openai_configured:
            return self._fallback_report(transaction, score, agent_outputs, retrieved_context, recommendation)

        try:
            from openai import OpenAI

            client = OpenAI(api_key=self.settings.openai_api_key)
            context_text = "\n".join(f"- {item.collection}: {item.content}" for item in retrieved_context)
            evidence_text = "\n".join(
                f"- {finding.agent_name} ({finding.risk_level}): {finding.summary}"
                for finding in agent_outputs
            )
            response = client.chat.completions.create(
                model="gpt-4o-mini",
                messages=[
                    {
                        "role": "system",
                        "content": (
                            "You write concise fraud investigation reports for analysts. "
                            "Explain evidence and recommendations, but do not claim to be the source of the fraud score."
                        ),
                    },
                    {
                        "role": "user",
                        "content": (
                            f"Transaction: {transaction.model_dump()}\n"
                            f"Score: {score.model_dump()}\n"
                            f"Recommendation: {recommendation}\n"
                            f"Agent evidence:\n{evidence_text}\n"
                            f"Retrieved context:\n{context_text}"
                        ),
                    },
                ],
                temperature=0.2,
            )
            return response.choices[0].message.content or self._fallback_report(
                transaction, score, agent_outputs, retrieved_context, recommendation
            )
        except Exception as exc:
            return (
                self._fallback_report(transaction, score, agent_outputs, retrieved_context, recommendation)
                + f"\n\nOpenAI live generation was skipped because of a runtime error: {exc.__class__.__name__}."
            )

    def _fallback_report(
        self,
        transaction: TransactionScoreRequest,
        score: FraudScoreResponse,
        agent_outputs: list[AgentFinding],
        retrieved_context: list[RetrievedContext],
        recommendation: str,
    ) -> str:
        evidence = "; ".join(f"{item.agent_name}: {item.summary}" for item in agent_outputs)
        context = "; ".join(item.content for item in retrieved_context[:2])
        return (
            f"Investigation summary: transaction {transaction.transaction_id or 'new'} at "
            f"{transaction.merchant} scored {score.fraud_probability:.2f} ({score.risk_level} risk). "
            f"Key evidence: {evidence}. Retrieved context: {context or 'No external context available.'} "
            f"Recommended analyst action: {recommendation}. The fraud score is produced by the model service; "
            "this report explains the supporting evidence for human review."
        )
