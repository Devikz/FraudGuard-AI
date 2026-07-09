from collections import Counter

from app.schemas.transaction import AgentFinding, FraudScoreResponse


class DecisionAgent:
    name = "Decision Agent"

    def recommend(self, score: FraudScoreResponse, agent_outputs: list[AgentFinding]) -> str:
        risk_counts = Counter(item.risk_level for item in agent_outputs)
        if score.fraud_probability >= 0.85 or risk_counts["high"] >= 3:
            return "BLOCK_AND_VERIFY"
        if score.fraud_probability >= 0.65 or risk_counts["high"] >= 1:
            return "ESCALATE"
        if score.fraud_probability >= 0.45 or risk_counts["medium"] >= 2:
            return "VERIFY"
        return "APPROVE"

    def summarize(self, recommendation: str, score: FraudScoreResponse, agent_outputs: list[AgentFinding]) -> AgentFinding:
        high_evidence = [item.summary for item in agent_outputs if item.risk_level == "high"]
        return AgentFinding(
            agent_name=self.name,
            risk_level=score.risk_level,
            summary=f"Recommended action is {recommendation}.",
            evidence=high_evidence or ["Recommendation is based on model score and combined agent findings."],
        )
