import { Cpu, Fingerprint, Percent } from "lucide-react";

import { CaseStatusBadge } from "@/components/ui/case-status-badge";
import { RiskBadge } from "@/components/ui/risk-badge";
import type { Investigation, Transaction } from "@/types";

export function CaseHeader({
  investigation,
  transaction
}: {
  investigation: Investigation;
  transaction: Transaction;
}) {
  const probability = investigation.score.fraud_probability;
  const displayRisk = probability >= 0.9 ? "critical" : investigation.score.risk_level;
  const percent = (probability * 100).toFixed(1);
  const riskEngineLabel = investigation.score.model_version === "ieee-cis-v1" ? "Risk Engine v1" : investigation.score.model_version;

  return (
    <section className="overflow-hidden rounded-xl border border-line bg-surface shadow-card">
      <div className="flex flex-col gap-5 border-b border-line p-5 md:flex-row md:items-center md:justify-between">
        <div className="flex items-start gap-4">
          <span className="flex h-11 w-11 items-center justify-center rounded-xl border border-line bg-elevated text-brand-bright">
            <Fingerprint aria-hidden="true" className="h-5 w-5" />
          </span>
          <div>
            <p className="text-xs font-semibold uppercase tracking-[0.14em] text-slate-500">Case</p>
            <div className="flex flex-wrap items-center gap-3">
              <h1 className="font-mono text-xl font-semibold tracking-tight text-slate-50">
                {transaction.transaction_id}
              </h1>
              <RiskBadge level={displayRisk} />
              <CaseStatusBadge status={transaction.status} />
            </div>
            <p className="mt-1 text-sm text-slate-400">
              {transaction.merchant} · ${transaction.amount.toLocaleString(undefined, { minimumFractionDigits: 2 })}{" "}
              {transaction.currency}
            </p>
          </div>
        </div>

        <div className="flex items-center gap-6 md:pl-6">
          <div>
            <p className="flex items-center gap-1 text-xs font-medium uppercase tracking-wide text-slate-500">
              <Percent aria-hidden="true" className="h-3 w-3" /> Fraud Probability
            </p>
            <p className="mt-1 text-3xl font-semibold tabular-nums text-slate-50">{percent}%</p>
          </div>
        </div>
      </div>

      <dl className="grid grid-cols-2 divide-x divide-line md:grid-cols-4">
        <MetaCell label="Risk Engine" value={riskEngineLabel} icon={<Cpu className="h-3 w-3" />} />
        <MetaCell label="Investigation ID" value={investigation.investigation_id} mono />
        <MetaCell label="Account" value={transaction.user_id} mono />
        <MetaCell label="Recommendation" value={formatRecommendation(investigation.recommendation)} />
      </dl>
    </section>
  );
}

function formatRecommendation(value: string): string {
  return value
    .replace(/_/g, " ")
    .toLowerCase()
    .replace(/\b\w/g, (char) => char.toUpperCase());
}

function MetaCell({
  label,
  value,
  mono,
  icon
}: {
  label: string;
  value: string;
  mono?: boolean;
  icon?: React.ReactNode;
}) {
  return (
    <div className="px-5 py-3.5">
      <dt className="flex items-center gap-1 text-[11px] font-semibold uppercase tracking-wide text-slate-500">
        {icon}
        {label}
      </dt>
      <dd className={`mt-1 truncate text-sm font-semibold text-slate-200 ${mono ? "font-mono" : ""}`}>{value}</dd>
    </div>
  );
}
