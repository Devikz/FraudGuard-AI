import { cn } from "@/lib/cn";

type PanelProps = {
  children: React.ReactNode;
  className?: string;
};

export function Panel({ children, className }: PanelProps) {
  return (
    <section className={cn("rounded-xl border border-line bg-surface p-5 shadow-card", className)}>{children}</section>
  );
}
