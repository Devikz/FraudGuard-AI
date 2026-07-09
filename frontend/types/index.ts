export type RiskLevel = "low" | "medium" | "high" | "critical";

export type Transaction = {
  transaction_id: string;
  user_id: string;
  amount: number;
  merchant: string;
  merchant_category: string;
  currency: string;
  country: string;
  device_type: string;
  transaction_hour: number;
  user_avg_amount: number;
  velocity_24h: number;
  is_new_device: boolean;
  is_new_merchant: boolean;
  previous_fraud_count: number;
  status: string;
  created_at?: string;
};

export type FraudScore = {
  fraud_probability: number;
  risk_level: RiskLevel;
  model_version: string;
};

export type AgentFinding = {
  agent_name: string;
  risk_level: RiskLevel;
  summary: string;
  evidence: string[];
};

export type RetrievedContext = {
  source: string;
  collection: string;
  content: string;
  score?: number;
};

export type Investigation = {
  investigation_id: string;
  transaction_id: string;
  fraud_probability: number;
  risk_level: RiskLevel;
  recommendation: string;
  agent_outputs: AgentFinding[];
  retrieved_context: RetrievedContext[];
  report: string;
  trace_id?: string;
  score: FraudScore;
};

export type AnalystAction = "approve" | "block" | "verify" | "escalate";

export type AnalystActionResponse = {
  case_id: string;
  action: AnalystAction;
  status: string;
  notes?: string;
  created_at: string;
};

export type DashboardMetric = {
  label: string;
  value: string;
  detail: string;
  tone: "teal" | "rose" | "amber" | "forest";
};

export type AnalyticsSummary = {
  open_cases: number;
  high_risk_transactions: number;
  blocked_amount: number;
  average_fraud_score: number;
};
