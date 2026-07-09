"use client";

import { usePathname } from "next/navigation";

import { Header } from "@/components/layout/header";
import { Sidebar } from "@/components/layout/sidebar";

const BARE_PREFIXES = ["/login"];

export function AppShell({
  children,
  clerkEnabled
}: {
  children: React.ReactNode;
  clerkEnabled: boolean;
}) {
  const pathname = usePathname() || "/";
  const isBare = pathname === "/" || BARE_PREFIXES.some((route) => pathname.startsWith(route));

  if (isBare) {
    return <div className="min-h-screen bg-base text-slate-200 app-grid-bg">{children}</div>;
  }

  return (
    <div className="min-h-screen bg-base text-slate-200 app-grid-bg">
      <div className="flex min-h-screen">
        <Sidebar />
        <div className="flex min-w-0 flex-1 flex-col">
          <Header clerkEnabled={clerkEnabled} />
          <main className="mx-auto w-full max-w-7xl flex-1 px-4 py-6 md:px-6 lg:py-8">{children}</main>
        </div>
      </div>
    </div>
  );
}
