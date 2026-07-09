"use client";

import { ShieldCheck } from "lucide-react";
import Link from "next/link";
import { usePathname } from "next/navigation";

import { navItems } from "@/components/layout/nav-config";
import { cn } from "@/lib/cn";

export function Sidebar() {
  const pathname = usePathname() || "/";

  return (
    <aside className="hidden w-64 shrink-0 border-r border-line bg-surface lg:flex lg:min-h-screen lg:flex-col">
      <div className="flex h-16 items-center gap-3 border-b border-line px-5">
        <div className="flex h-9 w-9 items-center justify-center rounded-lg bg-brand text-slate-950 shadow-[0_0_0_1px_rgba(255,255,255,0.08)_inset]">
          <ShieldCheck aria-hidden="true" className="h-5 w-5" />
        </div>
        <div>
          <p className="text-sm font-semibold text-slate-100">FraudGuard AI</p>
          <p className="text-[11px] font-medium uppercase tracking-[0.12em] text-slate-500">
            Fraud Investigation Platform
          </p>
        </div>
      </div>

      <nav className="flex flex-1 flex-col gap-1 px-3 py-4">
        <p className="px-3 pb-2 text-[11px] font-semibold uppercase tracking-[0.14em] text-slate-600">Workspace</p>
        {navItems.map((item) => {
          const active = item.match(pathname);
          return (
            <Link
              className={cn(
                "group relative flex h-10 items-center gap-3 rounded-lg px-3 text-sm font-medium transition-colors",
                active
                  ? "bg-elevated text-slate-100"
                  : "text-slate-400 hover:bg-elevated/60 hover:text-slate-200"
              )}
              href={item.href}
              key={item.label}
            >
              {active ? (
                <span className="absolute left-0 top-1/2 h-5 w-0.5 -translate-y-1/2 rounded-r-full bg-brand" />
              ) : null}
              <item.icon
                aria-hidden="true"
                className={cn("h-4 w-4 transition-colors", active ? "text-brand-bright" : "text-slate-500 group-hover:text-slate-300")}
              />
              {item.label}
            </Link>
          );
        })}
      </nav>

      <div className="border-t border-line p-4">
        <div className="rounded-lg border border-line bg-elevated p-3">
          <div className="flex items-center gap-2">
            <span className="relative flex h-2 w-2">
              <span className="absolute inline-flex h-full w-full animate-ping rounded-full bg-emerald-400/70" />
              <span className="relative inline-flex h-2 w-2 rounded-full bg-emerald-400" />
            </span>
            <p className="text-xs font-semibold text-slate-200">Local environment</p>
          </div>
          <p className="mt-1.5 text-[11px] text-slate-500">SQLite persistence · Risk engine</p>
        </div>
      </div>
    </aside>
  );
}
