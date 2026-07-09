import { Activity } from "lucide-react";

import { RiskBadge } from "@/components/ui/risk-badge";
import { SectionCard } from "@/components/ui/section-card";
import { cn } from "@/lib/cn";
import type { FraudScore } from "@/types";

export function FraudScoreGauge({ score }: { score: FraudScore }) {
  const probability = score.fraud_probability;
  const percent = Math.round(probability * 100);
  const displayRisk = probability >= 0.9 ? "critical" : score.risk_level;
  const riskEngineLabel = score.model_version === "ieee-cis-v1" ? "Risk Engine v1" : score.model_version;

  const barColor =
    probability >= 0.9
      ? "bg-rose-500"
      : probability >= 0.6
        ? "bg-orange-500"
        : probability >= 0.35
          ? "bg-amber-500"
          : "bg-emerald-500";

  return (
    <SectionCard title="Fraud Score" description="Model confidence for this transaction" icon={Activity}>
      <div className="flex items-end justify-between gap-3">
        <div className="flex items-baseline gap-1.5">
          <span className="text-5xl font-semibold tabular-nums text-slate-50">{percent}</span>
          <span className="pb-1.5 text-sm font-semibold text-slate-500">/ 100</span>
        </div>
        <RiskBadge level={displayRisk} />
      </div>

      <div className="mt-4 h-2.5 overflow-hidden rounded-full bg-elevated">
        <div className={cn("h-full rounded-full", barColor)} style={{ width: `${percent}%` }} />
      </div>

      <div className="mt-2 flex justify-between text-[11px] font-medium text-slate-500">
        <span>0</span>
        <span>Threshold 60</span>
        <span>100</span>
      </div>

      <dl className="mt-5 space-y-2.5 border-t border-line pt-4 text-sm">
        <div className="flex items-center justify-between">
          <dt className="text-slate-400">Risk engine</dt>
          <dd className="font-semibold text-slate-200">{riskEngineLabel}</dd>
        </div>
        <div className="flex items-center justify-between">
          <dt className="text-slate-400">Risk classification</dt>
          <dd className="font-semibold capitalize text-slate-200">{displayRisk}</dd>
        </div>
        <div className="flex items-center justify-between">
          <dt className="text-slate-400">Raw probability</dt>
          <dd className="font-mono font-semibold text-slate-200">{probability.toFixed(4)}</dd>
        </div>
      </dl>
    </SectionCard>
  );
}
