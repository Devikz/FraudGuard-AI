import { UserRound } from "lucide-react";

export function AuthControls() {
  return (
    <div className="flex items-center gap-2.5 rounded-full border border-line bg-surface py-1 pl-1 pr-3">
      <span className="flex h-7 w-7 items-center justify-center rounded-full bg-elevated text-slate-300">
        <UserRound aria-hidden="true" className="h-4 w-4" />
      </span>
      <div className="hidden leading-tight sm:block">
        <p className="text-xs font-semibold text-slate-200">Analyst Workspace</p>
        <p className="text-[10px] uppercase tracking-wide text-slate-500">Local Analyst Mode</p>
      </div>
    </div>
  );
}
