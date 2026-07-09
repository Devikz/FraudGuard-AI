import type { LucideIcon } from "lucide-react";

import { cn } from "@/lib/cn";

type SectionCardProps = {
  title?: string;
  description?: string;
  icon?: LucideIcon;
  action?: React.ReactNode;
  children: React.ReactNode;
  className?: string;
  bodyClassName?: string;
};

export function SectionCard({
  title,
  description,
  icon: Icon,
  action,
  children,
  className,
  bodyClassName
}: SectionCardProps) {
  const hasHeader = title || description || action || Icon;
  return (
    <section
      className={cn(
        "rounded-xl border border-line bg-surface shadow-card",
        className
      )}
    >
      {hasHeader ? (
        <header className="flex items-start justify-between gap-3 border-b border-line/70 px-5 py-4">
          <div className="flex items-start gap-3">
            {Icon ? (
              <span className="mt-0.5 flex h-9 w-9 shrink-0 items-center justify-center rounded-lg border border-line bg-elevated text-brand-bright">
                <Icon aria-hidden="true" className="h-[18px] w-[18px]" />
              </span>
            ) : null}
            <div>
              {title ? <h2 className="text-sm font-semibold text-slate-100">{title}</h2> : null}
              {description ? <p className="mt-0.5 text-xs text-slate-400">{description}</p> : null}
            </div>
          </div>
          {action ? <div className="shrink-0">{action}</div> : null}
        </header>
      ) : null}
      <div className={cn("px-5 py-4", bodyClassName)}>{children}</div>
    </section>
  );
}
