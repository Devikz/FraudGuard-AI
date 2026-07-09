from app.schemas.transaction import AgentFinding, TransactionScoreRequest


HIGH_RISK_CATEGORIES = {"electronics", "travel", "gift_cards", "crypto", "gaming"}


class MerchantAgent:
    name = "Merchant Agent"

    def run(self, transaction: TransactionScoreRequest) -> AgentFinding:
        evidence = []
        category = transaction.merchant_category.lower()
        if category in HIGH_RISK_CATEGORIES:
            evidence.append(f"Merchant category '{transaction.merchant_category}' has elevated fraud exposure.")
        if transaction.is_new_merchant:
            evidence.append("This is a first-time merchant for the user.")

        risk = "high" if category in HIGH_RISK_CATEGORIES and transaction.is_new_merchant else "medium" if evidence else "low"
        return AgentFinding(
            agent_name=self.name,
            risk_level=risk,
            summary="Merchant signals increase case risk." if evidence else "Merchant profile is routine.",
            evidence=evidence or ["Merchant category and history do not add significant risk."],
        )
