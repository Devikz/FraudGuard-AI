from app.agents.compliance_agent import ComplianceAgent
from app.agents.decision_agent import DecisionAgent
from app.agents.device_agent import DeviceAgent
from app.agents.historical_case_agent import HistoricalCaseAgent
from app.agents.location_agent import LocationAgent
from app.agents.merchant_agent import MerchantAgent
from app.agents.transaction_agent import TransactionAgent
from app.agents.user_behavior_agent import UserBehaviorAgent
from app.schemas.investigation import RetrievedContext
from app.schemas.transaction import AgentFinding, FraudScoreResponse, TransactionScoreRequest


class AgentOrchestrator:
    """Deterministic, LangGraph-ready orchestrator.

    The method boundaries mirror nodes in a future LangGraph state graph while
    staying simple enough to understand and test in the MVP.
    """

    def __init__(self) -> None:
        self.transaction_agent = TransactionAgent()
        self.user_behavior_agent = UserBehaviorAgent()
        self.device_agent = DeviceAgent()
        self.location_agent = LocationAgent()
        self.merchant_agent = MerchantAgent()
        self.historical_case_agent = HistoricalCaseAgent()
        self.compliance_agent = ComplianceAgent()
        self.decision_agent = DecisionAgent()

    def run(
        self,
        transaction: TransactionScoreRequest,
        score: FraudScoreResponse,
        retrieved_context: list[RetrievedContext],
    ) -> tuple[list[AgentFinding], str]:
        findings = [
            self.transaction_agent.run(transaction, score),
            self.user_behavior_agent.run(transaction),
            self.device_agent.run(transaction),
            self.location_agent.run(transaction),
            self.merchant_agent.run(transaction),
            self.historical_case_agent.run(transaction, retrieved_context),
            self.compliance_agent.run(transaction, score, retrieved_context),
        ]
        recommendation = self.decision_agent.recommend(score, findings)
        findings.append(self.decision_agent.summarize(recommendation, score, findings))
        return findings, recommendation
