import type { LucideIcon } from "lucide-react";
import { ArrowDownRight, ArrowUpRight } from "lucide-react";

import { cn } from "@/lib/cn";

export type StatTone = "brand" | "rose" | "amber" | "emerald" | "sky" | "violet";

type Trend = {
  direction: "up" | "down" | "flat";
  label: string;
  positive?: boolean;
};

type StatCardProps = {
  label: string;
  value: string;
  detail?: string;
  icon: LucideIcon;
  tone?: StatTone;
  trend?: Trend;
};

const toneClass: Record<StatTone, string> = {
  brand: "border-brand/25 bg-brand/10 text-brand-bright",
  rose: "border-rose-500/25 bg-rose-500/10 text-rose-300",
  amber: "border-amber-500/25 bg-amber-500/10 text-amber-300",
  emerald: "border-emerald-500/25 bg-emerald-500/10 text-emerald-300",
  sky: "border-sky-500/25 bg-sky-500/10 text-sky-300",
  violet: "border-violet-500/25 bg-violet-500/10 text-violet-300"
};

export function StatCard({ label, value, detail, icon: Icon, tone = "brand", trend }: StatCardProps) {
  return (
    <section className="group rounded-xl border border-line bg-surface p-4 shadow-card transition-colors hover:border-line/40 hover:bg-elevated/60">
      <div className="flex items-start justify-between gap-3">
        <p className="text-xs font-medium uppercase tracking-wide text-slate-400">{label}</p>
        <span className={cn("flex h-9 w-9 items-center justify-center rounded-lg border", toneClass[tone])}>
          <Icon aria-hidden="true" className="h-4 w-4" />
        </span>
      </div>
      <p className="mt-3 text-3xl font-semibold tracking-tight text-slate-50 tabular-nums">{value}</p>
      <div className="mt-2 flex items-center gap-2">
        {trend ? (
          <span
            className={cn(
              "inline-flex items-center gap-0.5 text-xs font-semibold",
              trend.positive ? "text-emerald-400" : "text-slate-400"
            )}
          >
            {trend.direction === "up" ? (
              <ArrowUpRight className="h-3.5 w-3.5" aria-hidden="true" />
            ) : trend.direction === "down" ? (
              <ArrowDownRight className="h-3.5 w-3.5" aria-hidden="true" />
            ) : null}
            {trend.label}
          </span>
        ) : null}
        {detail ? <p className="text-xs text-slate-500">{detail}</p> : null}
      </div>
    </section>
  );
}
