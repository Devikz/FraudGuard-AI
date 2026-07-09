import { Clock, DollarSign, Info } from "lucide-react";

import { BarList } from "@/components/charts/bar-list";
import { ScoreDistribution } from "@/components/charts/score-distribution";
import { PageHeader } from "@/components/ui/page-header";
import { SectionCard } from "@/components/ui/section-card";

export default function AnalyticsPage() {
  return (
    <div className="space-y-6">
      <PageHeader
        eyebrow="Analytics"
        title="Fraud Analytics"
        description="Risk distribution, analyst decision trends, and operational signals across the queue."
      />

      <div className="grid gap-6 xl:grid-cols-2">
        <BarList
          title="Cases by Risk Level"
          description="Reviewed investigations grouped by classification"
          items={[
            { label: "High", value: 7, color: "bg-orange-500" },
            { label: "Medium", value: 8, color: "bg-amber-500" },
            { label: "Low", value: 3, color: "bg-emerald-500" }
          ]}
        />
        <ScoreDistribution />
        <BarList
          title="Analyst Decisions"
          description="Recorded outcomes across investigations"
          items={[
            { label: "Approve", value: 22, color: "bg-emerald-500" },
            { label: "Block", value: 14, color: "bg-rose-500" },
            { label: "Verify", value: 18, color: "bg-violet-500" },
            { label: "Escalate", value: 9, color: "bg-orange-500" }
          ]}
        />
        <SectionCard
          title="Operational Signals"
          description="Illustrative operational metrics for the local demo"
          bodyClassName="space-y-3"
        >
          <div className="grid gap-3 sm:grid-cols-2">
            <div className="rounded-lg border border-line bg-elevated/40 p-4">
              <div className="flex items-center gap-2 text-slate-400">
                <DollarSign aria-hidden="true" className="h-4 w-4" />
                <p className="text-xs font-medium uppercase tracking-wide">LLM report cost</p>
              </div>
              <p className="mt-2 text-2xl font-semibold tabular-nums text-slate-50">$37.42</p>
            </div>
            <div className="rounded-lg border border-line bg-elevated/40 p-4">
              <div className="flex items-center gap-2 text-slate-400">
                <Clock aria-hidden="true" className="h-4 w-4" />
                <p className="text-xs font-medium uppercase tracking-wide">Avg agent latency</p>
              </div>
              <p className="mt-2 text-2xl font-semibold tabular-nums text-slate-50">1.8s</p>
            </div>
          </div>
          <p className="flex items-start gap-1.5 text-xs text-slate-500">
            <Info aria-hidden="true" className="mt-0.5 h-3.5 w-3.5 shrink-0" />
            These figures are illustrative placeholders for the local demo and are not sourced from a live metrics
            pipeline.
          </p>
        </SectionCard>
      </div>
    </div>
  );
}
