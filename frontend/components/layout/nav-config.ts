import { BarChart3, FileSearch, LayoutDashboard, type LucideIcon } from "lucide-react";

export type NavItem = {
  href: string;
  label: string;
  icon: LucideIcon;
  match: (pathname: string) => boolean;
};

export const navItems: NavItem[] = [
  {
    href: "/dashboard",
    label: "Dashboard",
    icon: LayoutDashboard,
    match: (pathname) => pathname === "/dashboard" || pathname === "/"
  },
  {
    href: "/cases/txn_001",
    label: "Investigations",
    icon: FileSearch,
    match: (pathname) => pathname.startsWith("/cases")
  },
  {
    href: "/analytics",
    label: "Analytics",
    icon: BarChart3,
    match: (pathname) => pathname.startsWith("/analytics")
  }
];

export type PageMeta = {
  title: string;
  description: string;
};

export function getPageMeta(pathname: string): PageMeta {
  if (pathname.startsWith("/cases")) {
    return {
      title: "Case Investigation",
      description: "Agentic fraud analysis, evidence, and analyst decisioning"
    };
  }
  if (pathname.startsWith("/analytics")) {
    return {
      title: "Analytics",
      description: "Risk distribution and analyst decision trends"
    };
  }
  if (pathname.startsWith("/settings")) {
    return {
      title: "Internal Diagnostics",
      description: "Local development status — not part of the analyst workspace"
    };
  }
  return {
    title: "Investigation Overview",
    description: "Real-time fraud queue health and model-backed risk signals"
  };
}
