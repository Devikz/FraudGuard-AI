import { SectionCard } from "@/components/ui/section-card";
import { cn } from "@/lib/cn";

type BarItem = {
  label: string;
  value: number;
  color: string;
};

export function BarList({ title, description, items }: { title: string; description?: string; items: BarItem[] }) {
  const max = Math.max(...items.map((item) => item.value), 1);
  const total = items.reduce((sum, item) => sum + item.value, 0);

  return (
    <SectionCard title={title} description={description} bodyClassName="space-y-4">
      {items.map((item) => {
        const share = total > 0 ? Math.round((item.value / total) * 100) : 0;
        return (
          <div key={item.label}>
            <div className="mb-1.5 flex items-center justify-between gap-3 text-sm">
              <span className="flex items-center gap-2 font-medium text-slate-300">
                <span className={cn("h-2 w-2 rounded-full", item.color)} />
                {item.label}
              </span>
              <span className="tabular-nums text-slate-400">
                <span className="font-semibold text-slate-200">{item.value}</span>
                <span className="ml-1.5 text-xs text-slate-500">{share}%</span>
              </span>
            </div>
            <div className="h-2 overflow-hidden rounded-full bg-elevated">
              <div
                className={cn("h-full rounded-full transition-all", item.color)}
                style={{ width: `${(item.value / max) * 100}%` }}
              />
            </div>
          </div>
        );
      })}
    </SectionCard>
  );
}
