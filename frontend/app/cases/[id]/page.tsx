import { ArrowLeft } from "lucide-react";
import Link from "next/link";

import { ActionButtons } from "@/components/cases/action-buttons";
import { AgentFindings } from "@/components/cases/agent-findings";
import { CaseHeader } from "@/components/cases/case-header";
import { FraudScoreGauge } from "@/components/cases/fraud-score-gauge";
import { ReportPanel } from "@/components/cases/report-panel";
import { RetrievedContextList } from "@/components/cases/retrieved-context-list";
import { TransactionSummary } from "@/components/cases/transaction-summary";
import { getInvestigation, getTransaction } from "@/lib/api";

export const dynamic = "force-dynamic";

type CasePageProps = {
  params: Promise<{ id: string }>;
};

export default async function CasePage({ params }: CasePageProps) {
  const { id } = await params;
  const [transaction, investigation] = await Promise.all([
    getTransaction(id),
    getInvestigation(`inv_${id}`)
  ]);

  return (
    <div className="space-y-6">
      <Link
        className="inline-flex items-center gap-1.5 text-sm font-medium text-slate-400 transition-colors hover:text-slate-200"
        href="/dashboard"
      >
        <ArrowLeft aria-hidden="true" className="h-4 w-4" />
        Back to Investigation Queue
      </Link>

      <CaseHeader investigation={investigation} transaction={transaction} />

      <div className="grid gap-6 xl:grid-cols-[1fr_340px]">
        <div className="space-y-6">
          <TransactionSummary transaction={transaction} />
          <AgentFindings findings={investigation.agent_outputs} />
          <RetrievedContextList context={investigation.retrieved_context} />
          <ReportPanel
            report={investigation.report}
            recommendation={investigation.recommendation}
            traceId={investigation.trace_id}
          />
        </div>

        <div className="space-y-6 xl:sticky xl:top-24 xl:self-start">
          <FraudScoreGauge score={investigation.score} />
          <ActionButtons caseId={id} />
        </div>
      </div>
    </div>
  );
}
