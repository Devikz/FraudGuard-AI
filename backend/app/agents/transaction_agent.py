from app.schemas.transaction import AgentFinding, FraudScoreResponse, TransactionScoreRequest


class TransactionAgent:
    name = "Transaction Agent"

    def run(self, transaction: TransactionScoreRequest, score: FraudScoreResponse) -> AgentFinding:
        amount_ratio = transaction.amount / max(transaction.user_avg_amount, 1.0)
        evidence: list[str] = []
        if amount_ratio >= 5:
            evidence.append(f"Amount is {amount_ratio:.1f}x higher than the user average.")
        if transaction.velocity_24h >= 5:
            evidence.append(f"{transaction.velocity_24h} transactions occurred in the last 24 hours.")
        if transaction.transaction_hour <= 5:
            evidence.append("Transaction occurred during an unusual overnight window.")

        return AgentFinding(
            agent_name=self.name,
            risk_level=score.risk_level if evidence else "low",
            summary="Transaction-level signals show elevated risk." if evidence else "Transaction amount and timing look normal.",
            evidence=evidence or ["No major amount, velocity, or timing anomalies detected."],
        )
