import { Receipt } from "lucide-react";

import { SectionCard } from "@/components/ui/section-card";
import type { Transaction } from "@/types";

function formatValue(value: string | number | boolean): string {
  if (typeof value === "boolean") return value ? "Yes" : "No";
  if (typeof value === "string") return value.replace(/_/g, " ");
  return String(value);
}

export function TransactionSummary({ transaction }: { transaction: Transaction }) {
  const fields: Array<{ key: keyof Transaction; label: string }> = [
    { key: "user_id", label: "Account" },
    { key: "merchant", label: "Merchant" },
    { key: "merchant_category", label: "Category" },
    { key: "country", label: "Country" },
    { key: "device_type", label: "Device" },
    { key: "transaction_hour", label: "Transaction Hour" },
    { key: "velocity_24h", label: "24h Velocity" },
    { key: "user_avg_amount", label: "User Avg Amount" },
    { key: "previous_fraud_count", label: "Prior Fraud Count" }
  ];

  return (
    <SectionCard
      title="Transaction Summary"
      description={`$${transaction.amount.toLocaleString(undefined, { minimumFractionDigits: 2 })} ${transaction.currency}`}
      icon={Receipt}
    >
      <dl className="grid gap-px overflow-hidden rounded-lg border border-line bg-line sm:grid-cols-2 lg:grid-cols-3">
        {fields.map((field) => (
          <div className="bg-surface px-4 py-3" key={String(field.key)}>
            <dt className="text-[11px] font-semibold uppercase tracking-wide text-slate-500">{field.label}</dt>
            <dd className="mt-1 break-words text-sm font-semibold capitalize text-slate-200">
              {formatValue(transaction[field.key] as string | number | boolean)}
            </dd>
          </div>
        ))}
      </dl>

      <div className="mt-3 flex flex-wrap gap-2">
        {transaction.is_new_device ? (
          <span className="inline-flex items-center gap-1.5 rounded-full border border-amber-500/25 bg-amber-500/10 px-2.5 py-1 text-xs font-medium text-amber-300">
            New device
          </span>
        ) : null}
        {transaction.is_new_merchant ? (
          <span className="inline-flex items-center gap-1.5 rounded-full border border-amber-500/25 bg-amber-500/10 px-2.5 py-1 text-xs font-medium text-amber-300">
            First-time merchant
          </span>
        ) : null}
        {transaction.previous_fraud_count > 0 ? (
          <span className="inline-flex items-center gap-1.5 rounded-full border border-rose-500/25 bg-rose-500/10 px-2.5 py-1 text-xs font-medium text-rose-300">
            Prior fraud on account
          </span>
        ) : null}
      </div>
    </SectionCard>
  );
}
