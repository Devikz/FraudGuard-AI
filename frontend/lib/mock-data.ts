import type { AgentFinding, DashboardMetric, Investigation, RetrievedContext, Transaction } from "@/types";

export const transactions: Transaction[] = [
  {
    transaction_id: "txn_001",
    user_id: "user_1042",
    amount: 1849.99,
    merchant: "Apex Electronics",
    merchant_category: "electronics",
    currency: "USD",
    country: "US",
    device_type: "new_mobile",
    transaction_hour: 2,
    user_avg_amount: 210,
    velocity_24h: 7,
    is_new_device: true,
    is_new_merchant: true,
    previous_fraud_count: 1,
    status: "open",
    created_at: "2026-07-05T11:18:00Z"
  },
  {
    transaction_id: "txn_002",
    user_id: "user_7190",
    amount: 89.45,
    merchant: "Green Market",
    merchant_category: "grocery",
    currency: "USD",
    country: "US",
    device_type: "known_mobile",
    transaction_hour: 18,
    user_avg_amount: 74,
    velocity_24h: 2,
    is_new_device: false,
    is_new_merchant: false,
    previous_fraud_count: 0,
    status: "review",
    created_at: "2026-07-05T10:24:00Z"
  },
  {
    transaction_id: "txn_003",
    user_id: "user_5581",
    amount: 1320,
    merchant: "Global Travel Hub",
    merchant_category: "travel",
    currency: "USD",
    country: "GB",
    device_type: "web",
    transaction_hour: 23,
    user_avg_amount: 145,
    velocity_24h: 5,
    is_new_device: false,
    is_new_merchant: true,
    previous_fraud_count: 0,
    status: "open",
    created_at: "2026-07-05T09:33:00Z"
  }
];

export const metrics: DashboardMetric[] = [
  { label: "Open cases", value: "18", detail: "+4 since morning queue", tone: "teal" },
  { label: "High risk", value: "7", detail: "3 need decision review", tone: "rose" },
  { label: "Blocked amount", value: "$42.9k", detail: "Pending customer verification", tone: "forest" },
  { label: "Avg score", value: "0.68", detail: "Across active investigations", tone: "amber" }
];

export const agentFindings: AgentFinding[] = [
  {
    agent_name: "Transaction Agent",
    risk_level: "high",
    summary: "Amount and velocity are both elevated.",
    evidence: ["Amount is 8.8x higher than user average.", "Seven transactions occurred in the last 24 hours."]
  },
  {
    agent_name: "Device Agent",
    risk_level: "medium",
    summary: "Device signals require review.",
    evidence: ["Transaction used a new mobile device.", "Device is not present in prior trusted sessions."]
  },
  {
    agent_name: "Merchant Agent",
    risk_level: "high",
    summary: "Merchant signals increase case risk.",
    evidence: ["Electronics category has elevated fraud exposure.", "This is a first-time merchant for the user."]
  },
  {
    agent_name: "Compliance Agent",
    risk_level: "high",
    summary: "Policy review supports block or verification.",
    evidence: ["High-risk card-not-present transactions require step-up verification."]
  }
];

export const retrievedContext: RetrievedContext[] = [
  {
    source: "historical_fraud_cases.md",
    collection: "fraud_cases",
    content: "Prior electronics fraud cases involved new mobile devices, overnight purchases, and rapid transaction velocity.",
    score: 0.86
  },
  {
    source: "bank_policy.md",
    collection: "bank_policies",
    content: "High-risk transactions should be blocked or verified when new device usage and amount deviation occur together.",
    score: 0.79
  },
  {
    source: "merchant_risk_notes.md",
    collection: "merchant_risk_profiles",
    content: "Electronics merchants frequently produce higher alert volume when paired with first-time merchant behavior.",
    score: 0.72
  }
];

export const investigation: Investigation = {
  investigation_id: "inv_txn_001",
  transaction_id: "txn_001",
  fraud_probability: 0.91,
  risk_level: "high",
  recommendation: "BLOCK_AND_VERIFY",
  score: {
    fraud_probability: 0.91,
    risk_level: "high",
    model_version: "ieee-cis-v1"
  },
  agent_outputs: agentFindings,
  retrieved_context: retrievedContext,
  report:
    "Transaction txn_001 scored high risk because amount, velocity, new-device activity, and first-time merchant behavior align with prior electronics fraud cases. The recommended action is block and verify. The model score is the quantitative signal; this report explains the evidence for analyst review.",
  trace_id: "demo-investigation-7f3a21"
};

export const investigations: Investigation[] = [
  investigation,
  {
    ...investigation,
    investigation_id: "inv_txn_003",
    transaction_id: "txn_003",
    fraud_probability: 0.73,
    risk_level: "medium",
    recommendation: "ESCALATE"
  }
];
