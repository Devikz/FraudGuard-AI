from app.schemas.transaction import AgentFinding, TransactionScoreRequest


class LocationAgent:
    name = "Location Agent"

    def run(self, transaction: TransactionScoreRequest) -> AgentFinding:
        evidence = []
        if transaction.country.upper() not in {"US", "USA"}:
            evidence.append(f"Transaction country is {transaction.country}, outside the expected US baseline.")
        if transaction.transaction_hour <= 5 and evidence:
            evidence.append("International activity also occurred during an unusual local time window.")

        return AgentFinding(
            agent_name=self.name,
            risk_level="medium" if evidence else "low",
            summary="Location is unusual for this transaction." if evidence else "Location does not add material risk.",
            evidence=evidence or ["No unusual location signal detected."],
        )
