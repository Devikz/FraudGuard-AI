from app.schemas.investigation import RetrievedContext
from app.schemas.transaction import AgentFinding, FraudScoreResponse, TransactionScoreRequest


class ComplianceAgent:
    name = "Compliance Agent"

    def run(
        self,
        transaction: TransactionScoreRequest,
        score: FraudScoreResponse,
        context: list[RetrievedContext],
    ) -> AgentFinding:
        policies = [item for item in context if item.collection == "bank_policies"]
        evidence = [f"{item.source}: {item.content[:180]}" for item in policies[:2]]
        if score.risk_level == "high":
            evidence.append("High-risk score requires block or step-up verification review.")

        return AgentFinding(
            agent_name=self.name,
            risk_level="high" if score.risk_level == "high" else "medium" if evidence else "low",
            summary="Policy review supports additional analyst action." if evidence else "No policy exception was found.",
            evidence=evidence or ["No matching policy context returned by retriever."],
        )
