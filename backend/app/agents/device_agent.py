from app.schemas.transaction import AgentFinding, TransactionScoreRequest


class DeviceAgent:
    name = "Device Agent"

    def run(self, transaction: TransactionScoreRequest) -> AgentFinding:
        evidence = []
        if transaction.is_new_device:
            evidence.append("Transaction used a new device for this user.")
        if "new" in transaction.device_type.lower():
            evidence.append(f"Device type was reported as {transaction.device_type}.")

        return AgentFinding(
            agent_name=self.name,
            risk_level="medium" if evidence else "low",
            summary="Device signals require review." if evidence else "Device appears familiar.",
            evidence=evidence or ["No new-device indicator was present."],
        )
