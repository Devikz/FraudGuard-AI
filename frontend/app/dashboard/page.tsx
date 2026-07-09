import { AlertTriangle, ArrowUpRight, ClipboardCheck, Gauge, ShieldAlert, Wallet } from "lucide-react";
import Link from "next/link";

import { BarList } from "@/components/charts/bar-list";
import { RecentInvestigationsTable } from "@/components/dashboard/recent-investigations-table";
import { RiskQueue } from "@/components/dashboard/risk-queue";
import { PageHeader } from "@/components/ui/page-header";
import { StatCard } from "@/components/ui/stat-card";
import { getAnalyticsSummary, getInvestigations, getTransactions } from "@/lib/api";

export const dynamic = "force-dynamic";

const PENDING_STATUSES = new Set(["open", "review", "verification_required", "escalated"]);

export default async function DashboardPage() {
  const [transactions, investigations, summary] = await Promise.all([
    getTransactions(),
    getInvestigations(),
    getAnalyticsSummary()
  ]);

  const totalTransactions = transactions.length;
  const highRiskCases = investigations.filter(
    (item) => item.risk_level === "high" || item.fraud_probability >= 0.6
  ).length;
  const detectionRate = investigations.length > 0 ? Math.round((highRiskCases / investigations.length) * 100) : 0;
  const averageScore = summary.average_fraud_score;
  const pendingReviews = transactions.filter((item) => PENDING_STATUSES.has(item.status)).length;
  const priorityInvestigation = [...investigations].sort(
    (left, right) => right.fraud_probability - left.fraud_probability
  )[0];
  const priorityTransactionId = priorityInvestigation?.transaction_id || transactions[0]?.transaction_id || "txn_001";

  const riskCounts = {
    High: investigations.filter((item) => item.risk_level === "high").length,
    Medium: investigations.filter((item) => item.risk_level === "medium").length,
    Low: investigations.filter((item) => item.risk_level === "low").length
  };
  const decisionCounts = {
    Approve: transactions.filter((item) => item.status === "approved").length,
    Block: transactions.filter((item) => item.status === "blocked").length,
    Verify: transactions.filter((item) => item.status === "verification_required").length,
    Escalate: transactions.filter((item) => item.status === "escalated").length
  };

  return (
    <div className="space-y-6">
      <PageHeader
        eyebrow="Fraud Operations"
        title="Investigation Overview"
        description="Real-time fraud queue health, model-backed risk signals, and analyst decision activity."
        actions={
          <Link
            className="inline-flex min-h-10 items-center justify-center gap-2 rounded-lg bg-brand px-3.5 text-sm font-semibold text-slate-950 transition-colors hover:bg-brand-bright"
            href={`/cases/${priorityTransactionId}`}
          >
            Open Priority Case
            <ArrowUpRight aria-hidden="true" className="h-4 w-4" />
          </Link>
        }
      />

      <div className="grid gap-3 sm:grid-cols-2 xl:grid-cols-5">
        <StatCard
          label="Total Transactions"
          value={totalTransactions.toLocaleString()}
          detail="In current dataset"
          icon={Wallet}
          tone="brand"
        />
        <StatCard
          label="High-Risk Cases"
          value={String(Math.max(highRiskCases, summary.high_risk_transactions))}
          detail="Flagged for review"
          icon={ShieldAlert}
          tone="rose"
        />
        <StatCard
          label="Fraud Detection Rate"
          value={`${detectionRate}%`}
          detail="Share of reviewed cases flagged"
          icon={AlertTriangle}
          tone="amber"
        />
        <StatCard
          label="Average Risk Score"
          value={averageScore.toFixed(2)}
          detail="Across stored investigations"
          icon={Gauge}
          tone="violet"
        />
        <StatCard
          label="Pending Reviews"
          value={String(Math.max(pendingReviews, summary.open_cases))}
          detail="Awaiting analyst decision"
          icon={ClipboardCheck}
          tone="sky"
        />
      </div>

      <div className="grid gap-6 xl:grid-cols-[1fr_360px]">
        <RecentInvestigationsTable investigations={investigations} transactions={transactions} />
        <RiskQueue transactions={transactions} />
      </div>

      <div className="grid gap-6 lg:grid-cols-2">
        <BarList
          title="Cases by Risk Level"
          description="Distribution of reviewed investigations"
          items={[
            { label: "High", value: riskCounts.High, color: "bg-orange-500" },
            { label: "Medium", value: riskCounts.Medium, color: "bg-amber-500" },
            { label: "Low", value: riskCounts.Low, color: "bg-emerald-500" }
          ]}
        />
        <BarList
          title="Analyst Decisions"
          description="Recorded outcomes across the queue"
          items={[
            { label: "Approve", value: decisionCounts.Approve, color: "bg-emerald-500" },
            { label: "Block", value: decisionCounts.Block, color: "bg-rose-500" },
            { label: "Verify", value: decisionCounts.Verify, color: "bg-violet-500" },
            { label: "Escalate", value: decisionCounts.Escalate, color: "bg-orange-500" }
          ]}
        />
      </div>
    </div>
  );
}
