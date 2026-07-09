"use client";

import { ShieldCheck } from "lucide-react";
import Link from "next/link";
import { usePathname } from "next/navigation";

import { AuthControls } from "@/components/layout/auth-controls";
import { ClerkAuthControls } from "@/components/layout/clerk-auth-controls";
import { getPageMeta, navItems } from "@/components/layout/nav-config";
import { cn } from "@/lib/cn";

export function Header({ clerkEnabled }: { clerkEnabled: boolean }) {
  const pathname = usePathname() || "/";
  const meta = getPageMeta(pathname);

  return (
    <header className="sticky top-0 z-20 border-b border-line bg-base/85 backdrop-blur">
      <div className="flex h-16 items-center justify-between gap-3 px-4 md:px-6">
        <div className="flex items-center gap-3">
          <Link href="/dashboard" className="flex items-center gap-2.5 lg:hidden">
            <span className="flex h-8 w-8 items-center justify-center rounded-lg bg-brand text-slate-950">
              <ShieldCheck aria-hidden="true" className="h-[18px] w-[18px]" />
            </span>
            <span className="text-sm font-semibold text-slate-100">FraudGuard AI</span>
          </Link>
          <div className="hidden lg:block">
            <p className="text-sm font-semibold text-slate-100">{meta.title}</p>
            <p className="text-xs text-slate-500">{meta.description}</p>
          </div>
        </div>

        <div className="flex items-center gap-3">
          <span className="hidden items-center gap-1.5 rounded-full border border-line bg-surface px-2.5 py-1 text-[11px] font-medium text-slate-400 sm:inline-flex">
            <span className="h-1.5 w-1.5 rounded-full bg-emerald-400" />
            Systems operational
          </span>
          {clerkEnabled ? <ClerkAuthControls /> : <AuthControls />}
        </div>
      </div>

      <nav className="flex items-center gap-1 overflow-x-auto border-t border-line px-3 py-2 lg:hidden">
        {navItems.map((item) => {
          const active = item.match(pathname);
          return (
            <Link
              className={cn(
                "flex shrink-0 items-center gap-2 rounded-lg px-3 py-1.5 text-xs font-semibold transition-colors",
                active ? "bg-elevated text-slate-100" : "text-slate-400 hover:text-slate-200"
              )}
              href={item.href}
              key={item.label}
            >
              <item.icon aria-hidden="true" className="h-3.5 w-3.5" />
              {item.label}
            </Link>
          );
        })}
      </nav>
    </header>
  );
}
