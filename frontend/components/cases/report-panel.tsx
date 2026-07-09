import { Gavel } from "lucide-react";

import { Badge } from "@/components/ui/badge";
import { SectionCard } from "@/components/ui/section-card";

function formatRecommendation(value: string): string {
  return value
    .replace(/_/g, " ")
    .toLowerCase()
    .replace(/\b\w/g, (char) => char.toUpperCase());
}

function toneForRecommendation(value: string) {
  const normalized = value.toUpperCase();
  if (normalized.includes("BLOCK")) return "danger" as const;
  if (normalized.includes("APPROVE")) return "success" as const;
  if (normalized.includes("ESCALATE")) return "warning" as const;
  return "info" as const;
}

export function ReportPanel({
  report,
  recommendation,
  traceId
}: {
  report: string;
  recommendation: string;
  traceId?: string;
}) {
  return (
    <SectionCard
      title="Recommended Decision"
      description="Model-backed recommendation with narrative rationale"
      icon={Gavel}
    >
      <div className="flex flex-wrap items-center gap-3 rounded-lg border border-line bg-elevated/50 px-4 py-3">
        <span className="text-xs font-medium uppercase tracking-wide text-slate-500">Recommendation</span>
        <Badge tone={toneForRecommendation(recommendation)}>{formatRecommendation(recommendation)}</Badge>
      </div>

      <div className="mt-4">
        <p className="text-[11px] font-semibold uppercase tracking-wide text-slate-500">Investigation narrative</p>
        <p className="mt-2 text-sm leading-relaxed text-slate-300">{report}</p>
      </div>

      {traceId ? (
        <p className="mt-4 border-t border-line pt-3 text-xs text-slate-500">
          Trace ID: <span className="font-mono text-slate-400">{traceId}</span>
        </p>
      ) : null}
    </SectionCard>
  );
}
