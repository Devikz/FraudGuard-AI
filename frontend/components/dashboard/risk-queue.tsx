import { ArrowUpRight, Clock, Cpu, Gauge } from "lucide-react";
import Link from "next/link";

import { CaseStatusBadge } from "@/components/ui/case-status-badge";
import { EmptyState } from "@/components/ui/empty-state";
import { SectionCard } from "@/components/ui/section-card";
import type { Transaction } from "@/types";

export function RiskQueue({ transactions }: { transactions: Transaction[] }) {
  const priority = transactions.slice(0, 4);

  return (
    <SectionCard
      title="Priority Signals"
      description="Highest-attention transactions"
      icon={Gauge}
      bodyClassName="space-y-3"
    >
      {priority.length === 0 ? (
        <EmptyState title="Queue is clear" description="No priority signals require attention." />
      ) : (
        priority.map((transaction) => (
          <Link
            className="block rounded-lg border border-line bg-elevated/40 p-3 transition-colors hover:border-line/50 hover:bg-elevated"
            href={`/cases/${transaction.transaction_id}`}
            key={transaction.transaction_id}
          >
            <div className="flex items-start justify-between gap-3">
              <div className="min-w-0">
                <p className="truncate text-sm font-semibold text-slate-100">{transaction.merchant}</p>
                <p className="font-mono text-xs text-slate-500">{transaction.transaction_id}</p>
              </div>
              <p className="shrink-0 text-sm font-semibold tabular-nums text-slate-200">
                ${transaction.amount.toLocaleString()}
              </p>
            </div>
            <div className="mt-3 flex flex-wrap items-center gap-2">
              <CaseStatusBadge status={transaction.status} />
              <span className="inline-flex items-center gap-1 rounded-md border border-line bg-surface px-2 py-0.5 text-[11px] text-slate-400">
                <Cpu aria-hidden="true" className="h-3 w-3" />
                {transaction.device_type.replace(/_/g, " ")}
              </span>
              <span className="inline-flex items-center gap-1 rounded-md border border-line bg-surface px-2 py-0.5 text-[11px] text-slate-400">
                <Clock aria-hidden="true" className="h-3 w-3" />
                {transaction.velocity_24h} / 24h
              </span>
            </div>
            <div className="mt-3 inline-flex items-center gap-1 text-xs font-semibold text-brand-bright">
              Review Case
              <ArrowUpRight aria-hidden="true" className="h-3.5 w-3.5" />
            </div>
          </Link>
        ))
      )}
    </SectionCard>
  );
}
