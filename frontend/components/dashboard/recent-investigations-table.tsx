import { ArrowUpRight } from "lucide-react";
import Link from "next/link";

import { EmptyState } from "@/components/ui/empty-state";
import { RiskBadge } from "@/components/ui/risk-badge";
import { cn } from "@/lib/cn";
import type { Investigation, Transaction } from "@/types";

function formatRecommendation(value: string): string {
  return value
    .replace(/_/g, " ")
    .toLowerCase()
    .replace(/\b\w/g, (char) => char.toUpperCase());
}

export function RecentInvestigationsTable({
  transactions,
  investigations
}: {
  transactions: Transaction[];
  investigations: Investigation[];
}) {
  const investigationsByTransaction = new Map(investigations.map((item) => [item.transaction_id, item]));

  return (
    <section className="overflow-hidden rounded-xl border border-line bg-surface shadow-card">
      <header className="flex items-center justify-between gap-3 border-b border-line px-5 py-4">
        <div>
          <h2 className="text-sm font-semibold text-slate-100">Investigation Queue</h2>
          <p className="text-xs text-slate-400">Suspicious transactions flagged for analyst review</p>
        </div>
        <span className="rounded-full border border-line bg-elevated px-2.5 py-1 text-xs font-medium text-slate-400">
          {transactions.length} {transactions.length === 1 ? "case" : "cases"}
        </span>
      </header>

      {transactions.length === 0 ? (
        <div className="p-5">
          <EmptyState
            title="No transactions in the queue"
            description="Suspicious transactions will appear here once the scoring pipeline processes new activity."
          />
        </div>
      ) : (
        <div className="overflow-x-auto">
          <table className="min-w-full text-left text-sm">
            <thead>
              <tr className="border-b border-line text-[11px] uppercase tracking-wide text-slate-500">
                <th className="px-5 py-3 font-semibold">Transaction</th>
                <th className="px-5 py-3 font-semibold">Merchant</th>
                <th className="px-5 py-3 font-semibold">Amount</th>
                <th className="px-5 py-3 font-semibold">Risk</th>
                <th className="px-5 py-3 font-semibold">Fraud Probability</th>
                <th className="px-5 py-3 font-semibold">Recommended Decision</th>
                <th className="px-5 py-3 font-semibold" />
              </tr>
            </thead>
            <tbody className="divide-y divide-line/70">
              {transactions.map((transaction) => {
                const inv = investigationsByTransaction.get(transaction.transaction_id);
                const probability = inv?.fraud_probability ?? 0;
                const risk = inv ? inv.risk_level : "low";
                const displayRisk = inv && probability >= 0.9 ? "critical" : risk;
                return (
                  <tr
                    className="group cursor-pointer transition-colors hover:bg-elevated/70"
                    key={transaction.transaction_id}
                  >
                    <td className="px-5 py-3.5">
                      <Link
                        className="font-mono text-sm font-semibold text-slate-100 transition-colors hover:text-brand-bright"
                        href={`/cases/${transaction.transaction_id}`}
                      >
                        {transaction.transaction_id}
                      </Link>
                      <p className="mt-0.5 text-xs text-slate-500">{transaction.user_id}</p>
                    </td>
                    <td className="px-5 py-3.5 text-slate-300">
                      {transaction.merchant}
                      <p className="mt-0.5 text-xs capitalize text-slate-500">{transaction.merchant_category}</p>
                    </td>
                    <td className="px-5 py-3.5 font-medium tabular-nums text-slate-200">
                      ${transaction.amount.toLocaleString(undefined, { minimumFractionDigits: 2 })}
                    </td>
                    <td className="px-5 py-3.5">
                      {inv ? <RiskBadge level={displayRisk} /> : <span className="text-xs text-slate-500">Not scored</span>}
                    </td>
                    <td className="px-5 py-3.5">
                      {inv ? (
                        <div className="flex items-center gap-2">
                          <div className="h-1.5 w-16 overflow-hidden rounded-full bg-elevated">
                            <div
                              className={cn(
                                "h-full rounded-full",
                                probability >= 0.9
                                  ? "bg-rose-500"
                                  : probability >= 0.6
                                    ? "bg-orange-500"
                                    : probability >= 0.35
                                      ? "bg-amber-500"
                                      : "bg-emerald-500"
                              )}
                              style={{ width: `${Math.round(probability * 100)}%` }}
                            />
                          </div>
                          <span className="text-xs font-semibold tabular-nums text-slate-300">
                            {(probability * 100).toFixed(1)}%
                          </span>
                        </div>
                      ) : (
                        <span className="text-xs text-slate-500">—</span>
                      )}
                    </td>
                    <td className="px-5 py-3.5 text-slate-300">
                      {inv ? formatRecommendation(inv.recommendation) : "Pending"}
                    </td>
                    <td className="px-5 py-3.5 text-right">
                      <Link
                        className="inline-flex items-center gap-1 rounded-full border border-line bg-elevated px-2.5 py-1 text-xs font-semibold text-slate-300 transition-colors group-hover:border-brand/40 group-hover:text-brand-bright"
                        href={`/cases/${transaction.transaction_id}`}
                      >
                        Review Case
                        <ArrowUpRight aria-hidden="true" className="h-3.5 w-3.5" />
                      </Link>
                    </td>
                  </tr>
                );
              })}
            </tbody>
          </table>
        </div>
      )}
    </section>
  );
}
