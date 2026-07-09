import type { LucideIcon } from "lucide-react";

import { cn } from "@/lib/cn";

type ButtonProps = {
  children: React.ReactNode;
  disabled?: boolean;
  icon?: LucideIcon;
  onClick?: () => void;
  tone?: "primary" | "neutral" | "danger" | "success" | "ghost";
  size?: "sm" | "md";
  className?: string;
  type?: "button" | "submit";
};

const toneClass: Record<NonNullable<ButtonProps["tone"]>, string> = {
  primary:
    "bg-brand text-slate-950 hover:bg-brand-bright focus-visible:ring-brand/50 shadow-[0_1px_0_0_rgba(255,255,255,0.15)_inset]",
  neutral: "border border-line bg-elevated text-slate-200 hover:bg-raised hover:border-line/50 focus-visible:ring-slate-500/40",
  danger: "bg-rose-500/90 text-white hover:bg-rose-500 focus-visible:ring-rose-500/40",
  success: "bg-emerald-500/90 text-slate-950 hover:bg-emerald-400 focus-visible:ring-emerald-500/40",
  ghost: "text-slate-300 hover:bg-elevated hover:text-slate-100 focus-visible:ring-slate-500/40"
};

const sizeClass: Record<NonNullable<ButtonProps["size"]>, string> = {
  sm: "min-h-8 px-2.5 text-xs",
  md: "min-h-10 px-3.5 text-sm"
};

export function Button({
  children,
  disabled = false,
  icon: Icon,
  onClick,
  tone = "neutral",
  size = "md",
  className,
  type = "button"
}: ButtonProps) {
  return (
    <button
      className={cn(
        "inline-flex items-center justify-center gap-2 rounded-lg font-semibold transition-colors duration-150",
        "focus-visible:outline-none focus-visible:ring-2 focus-visible:ring-offset-0",
        "disabled:cursor-not-allowed disabled:opacity-50",
        toneClass[tone],
        sizeClass[size],
        className
      )}
      disabled={disabled}
      onClick={onClick}
      type={type}
    >
      {Icon ? <Icon aria-hidden="true" className="h-4 w-4 shrink-0" /> : null}
      <span>{children}</span>
    </button>
  );
}
