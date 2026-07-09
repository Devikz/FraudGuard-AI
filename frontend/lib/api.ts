import { investigation, investigations, metrics, transactions } from "@/lib/mock-data";
import type { AnalystAction, AnalystActionResponse, AnalyticsSummary, DashboardMetric, Investigation, Transaction } from "@/types";

const API_BASE_URL = process.env.NEXT_PUBLIC_API_BASE_URL || "http://localhost:8000";

async function getJson<T>(path: string, fallback: T): Promise<T> {
  try {
    const response = await fetch(`${API_BASE_URL}${path}`, { cache: "no-store" });
    if (!response.ok) {
      return fallback;
    }
    return (await response.json()) as T;
  } catch {
    return fallback;
  }
}

export async function getTransactions(): Promise<Transaction[]> {
  return getJson<Transaction[]>("/api/transactions", transactions);
}

export async function getTransaction(id: string): Promise<Transaction> {
  return getJson<Transaction>(`/api/transactions/${id}`, transactions.find((item) => item.transaction_id === id) || transactions[0]);
}

export async function getInvestigations(): Promise<Investigation[]> {
  return getJson<Investigation[]>("/api/investigations", investigations);
}

export async function getInvestigation(id: string): Promise<Investigation> {
  return getJson<Investigation>(`/api/investigations/${id}`, id === "inv_txn_003" ? investigations[1] : investigation);
}

export async function getAnalyticsSummary(): Promise<AnalyticsSummary> {
  return getJson<AnalyticsSummary>("/api/analytics/summary", {
    open_cases: 18,
    high_risk_transactions: 7,
    blocked_amount: 42850.25,
    average_fraud_score: 0.68
  });
}

export function analyticsToMetrics(summary: AnalyticsSummary): DashboardMetric[] {
  if (!summary) {
    return metrics;
  }

  return [
    {
      label: "Open cases",
      value: String(summary.open_cases),
      detail: "Persisted queue records",
      tone: "teal"
    },
    {
      label: "High risk",
      value: String(summary.high_risk_transactions),
      detail: "Model-backed investigations",
      tone: "rose"
    },
    {
      label: "Blocked amount",
      value: `$${summary.blocked_amount.toLocaleString(undefined, { maximumFractionDigits: 1 })}`,
      detail: "Saved analyst decisions",
      tone: "forest"
    },
    {
      label: "Avg score",
      value: summary.average_fraud_score.toFixed(2),
      detail: "Across stored investigations",
      tone: "amber"
    }
  ];
}

export async function recordCaseAction(
  caseId: string,
  action: AnalystAction,
  notes?: string
): Promise<AnalystActionResponse> {
  const response = await fetch(`${API_BASE_URL}/api/cases/${caseId}/${action}`, {
    method: "POST",
    headers: {
      "Content-Type": "application/json"
    },
    body: JSON.stringify({ notes })
  });

  if (!response.ok) {
    throw new Error(`Unable to record ${action} for ${caseId}`);
  }

  return (await response.json()) as AnalystActionResponse;
}
