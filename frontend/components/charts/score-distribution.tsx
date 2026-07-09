import { SectionCard } from "@/components/ui/section-card";

const buckets = [
  { label: "0.0–0.3", value: 30, tone: "bg-emerald-500", risk: "Low" },
  { label: "0.3–0.6", value: 55, tone: "bg-amber-500", risk: "Medium" },
  { label: "0.6–0.8", value: 75, tone: "bg-orange-500", risk: "High" },
  { label: "0.8–1.0", value: 92, tone: "bg-rose-500", risk: "Critical" }
];

export function ScoreDistribution() {
  const max = Math.max(...buckets.map((bucket) => bucket.value));

  return (
    <SectionCard title="Model Score Distribution" description="Fraud probability spread across scored transactions">
      <div className="flex h-52 items-end gap-4">
        {buckets.map((bucket) => (
          <div className="flex h-full flex-1 flex-col justify-end gap-2" key={bucket.label}>
            <span className="text-center text-xs font-semibold tabular-nums text-slate-400">{bucket.value}</span>
            <div
              className={`min-h-2 rounded-t-md ${bucket.tone}`}
              style={{ height: `${(bucket.value / max) * 100}%` }}
            />
            <div className="text-center">
              <p className="text-[11px] font-medium text-slate-300">{bucket.label}</p>
              <p className="text-[10px] uppercase tracking-wide text-slate-600">{bucket.risk}</p>
            </div>
          </div>
        ))}
      </div>
    </SectionCard>
  );
}
