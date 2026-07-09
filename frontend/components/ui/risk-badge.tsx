import { cn } from "@/lib/cn";
import type { RiskLevel } from "@/types";

type RiskBadgeProps = {
  level: RiskLevel;
  className?: string;
  withDot?: boolean;
};

const config: Record<RiskLevel, { label: string; className: string; dot: string }> = {
  low: {
    label: "Low",
    className: "border-emerald-500/25 bg-emerald-500/10 text-emerald-300",
    dot: "bg-emerald-400"
  },
  medium: {
    label: "Medium",
    className: "border-amber-500/25 bg-amber-500/10 text-amber-300",
    dot: "bg-amber-400"
  },
  high: {
    label: "High",
    className: "border-orange-500/30 bg-orange-500/10 text-orange-300",
    dot: "bg-orange-400"
  },
  critical: {
    label: "Critical",
    className: "border-rose-500/30 bg-rose-500/12 text-rose-300",
    dot: "bg-rose-400"
  }
};

/**
 * Derive a display risk tier from a model probability. Critical is a
 * frontend-only presentation tier above the backend's "high" level.
 */
export function riskFromProbability(probability: number): RiskLevel {
  if (probability >= 0.9) return "critical";
  if (probability >= 0.6) return "high";
  if (probability >= 0.35) return "medium";
  return "low";
}

export function RiskBadge({ level, className, withDot = true }: RiskBadgeProps) {
  const tone = config[level] ?? config.low;
  return (
    <span
      className={cn(
        "inline-flex h-6 items-center gap-1.5 rounded-full border px-2.5 text-xs font-semibold tracking-wide",
        tone.className,
        className
      )}
    >
      {withDot ? <span className={cn("h-1.5 w-1.5 rounded-full", tone.dot)} /> : null}
      {tone.label}
    </span>
  );
}
