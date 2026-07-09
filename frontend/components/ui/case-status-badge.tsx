import { cn } from "@/lib/cn";

type CaseStatusBadgeProps = {
  status: string;
  className?: string;
};

const config: Record<string, { label: string; className: string }> = {
  open: { label: "Open", className: "border-sky-500/25 bg-sky-500/10 text-sky-300" },
  review: { label: "In Review", className: "border-amber-500/25 bg-amber-500/10 text-amber-300" },
  verification_required: {
    label: "Verification Required",
    className: "border-violet-500/25 bg-violet-500/10 text-violet-300"
  },
  escalated: { label: "Escalated", className: "border-orange-500/25 bg-orange-500/10 text-orange-300" },
  blocked: { label: "Blocked", className: "border-rose-500/25 bg-rose-500/10 text-rose-300" },
  approved: { label: "Approved", className: "border-emerald-500/25 bg-emerald-500/10 text-emerald-300" },
  closed: { label: "Closed", className: "border-slate-500/25 bg-slate-500/10 text-slate-300" }
};

function formatFallback(status: string): string {
  return status
    .replace(/_/g, " ")
    .replace(/\b\w/g, (char) => char.toUpperCase());
}

export function CaseStatusBadge({ status, className }: CaseStatusBadgeProps) {
  const tone = config[status] ?? {
    label: formatFallback(status),
    className: "border-slate-500/25 bg-slate-500/10 text-slate-300"
  };
  return (
    <span
      className={cn(
        "inline-flex h-6 items-center rounded-full border px-2.5 text-xs font-semibold tracking-wide",
        tone.className,
        className
      )}
    >
      {tone.label}
    </span>
  );
}
