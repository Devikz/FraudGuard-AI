import { cn } from "@/lib/cn";

export function Skeleton({ className }: { className?: string }) {
  return <div className={cn("animate-pulse rounded-md bg-elevated/80", className)} />;
}

type LoadingStateProps = {
  rows?: number;
  className?: string;
  label?: string;
};

export function LoadingState({ rows = 4, className, label = "Loading data" }: LoadingStateProps) {
  return (
    <div className={cn("rounded-xl border border-line bg-surface p-5 shadow-card", className)} aria-busy="true" aria-label={label}>
      <div className="flex items-center justify-between">
        <Skeleton className="h-4 w-40" />
        <Skeleton className="h-4 w-16" />
      </div>
      <div className="mt-5 space-y-3">
        {Array.from({ length: rows }).map((_, index) => (
          <div className="flex items-center gap-4" key={index}>
            <Skeleton className="h-9 w-9 rounded-lg" />
            <Skeleton className="h-4 flex-1" />
            <Skeleton className="h-4 w-20" />
            <Skeleton className="h-6 w-16 rounded-full" />
          </div>
        ))}
      </div>
    </div>
  );
}
