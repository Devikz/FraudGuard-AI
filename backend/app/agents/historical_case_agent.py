from app.schemas.investigation import RetrievedContext
from app.schemas.transaction import AgentFinding, TransactionScoreRequest


class HistoricalCaseAgent:
    name = "Historical Case Agent"

    def run(
        self,
        transaction: TransactionScoreRequest,
        context: list[RetrievedContext],
    ) -> AgentFinding:
        matches = [item for item in context if item.collection == "fraud_cases"]
        if not matches:
            return AgentFinding(
                agent_name=self.name,
                risk_level="low",
                summary="No close historical case pattern was found.",
                evidence=["Retriever did not return historical fraud cases for this transaction."],
            )

        return AgentFinding(
            agent_name=self.name,
            risk_level="medium",
            summary="Similar historical fraud patterns were retrieved.",
            evidence=[f"{item.source}: {item.content[:180]}" for item in matches[:2]],
        )
