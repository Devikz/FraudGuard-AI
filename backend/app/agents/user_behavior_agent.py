from app.schemas.transaction import AgentFinding, TransactionScoreRequest


class UserBehaviorAgent:
    name = "User Behavior Agent"

    def run(self, transaction: TransactionScoreRequest) -> AgentFinding:
        evidence: list[str] = []
        amount_ratio = transaction.amount / max(transaction.user_avg_amount, 1.0)
        if amount_ratio >= 3:
            evidence.append("Spend is materially above the user's historical average.")
        if transaction.previous_fraud_count:
            evidence.append(f"User has {transaction.previous_fraud_count} previous fraud-related alert(s).")

        risk = "high" if transaction.previous_fraud_count and amount_ratio >= 3 else "medium" if evidence else "low"
        return AgentFinding(
            agent_name=self.name,
            risk_level=risk,
            summary="User behavior differs from the expected profile." if evidence else "User behavior is consistent with prior activity.",
            evidence=evidence or ["No previous fraud history or major spending deviation found."],
        )
