import { ArrowRight, Lock, ShieldCheck, Sparkles, Workflow } from "lucide-react";
import Link from "next/link";

import { LoginClerkButton } from "@/components/layout/login-clerk-button";

const TAGLINE = "An Agentic AI Platform for Real-Time Financial Fraud Investigation";

const highlights = [
  { icon: Workflow, title: "Agentic investigations", detail: "Multi-agent evidence with retrieved policy and historical context." },
  { icon: ShieldCheck, title: "Fraud probability scoring", detail: "ML-backed risk analysis on every transaction." },
  { icon: Sparkles, title: "Analyst decisioning", detail: "Approve, block, verify, or escalate with a full audit trail." }
];

export function LandingView({ clerkEnabled }: { clerkEnabled: boolean }) {
  return (
    <div className="flex min-h-screen items-center justify-center p-4 md:p-8">
      <div className="grid w-full max-w-5xl overflow-hidden rounded-2xl border border-line bg-surface shadow-pop lg:grid-cols-2">
        <div className="relative hidden flex-col justify-between border-r border-line bg-elevated/50 p-10 lg:flex">
          <div className="flex items-center gap-3">
            <span className="flex h-10 w-10 items-center justify-center rounded-xl bg-brand text-slate-950">
              <ShieldCheck aria-hidden="true" className="h-5 w-5" />
            </span>
            <div>
              <p className="text-sm font-semibold text-slate-100">FraudGuard AI</p>
              <p className="text-[11px] font-medium uppercase tracking-[0.14em] text-slate-500">
                Fraud Investigation Platform
              </p>
            </div>
          </div>

          <div>
            <h1 className="text-2xl font-semibold leading-snug tracking-tight text-slate-50">{TAGLINE}</h1>
            <p className="mt-3 text-sm leading-relaxed text-slate-400">
              A security operations console that helps fraud analysts move from a raw alert to an explainable
              decision — combining model scoring, specialized agents, and retrieved policy and historical context.
            </p>
            <ul className="mt-8 space-y-5">
              {highlights.map((item) => (
                <li className="flex items-start gap-3" key={item.title}>
                  <span className="flex h-9 w-9 shrink-0 items-center justify-center rounded-lg border border-line bg-surface text-brand-bright">
                    <item.icon aria-hidden="true" className="h-4 w-4" />
                  </span>
                  <div>
                    <p className="text-sm font-semibold text-slate-200">{item.title}</p>
                    <p className="text-xs text-slate-500">{item.detail}</p>
                  </div>
                </li>
              ))}
            </ul>
          </div>

          <p className="text-xs text-slate-600">Local demo environment · not a production deployment.</p>
        </div>

        <div className="flex flex-col justify-center p-8 md:p-10">
          <div className="mx-auto w-full max-w-sm">
            <div className="mb-8 lg:hidden">
              <div className="flex items-center gap-3">
                <span className="flex h-10 w-10 items-center justify-center rounded-xl bg-brand text-slate-950">
                  <ShieldCheck aria-hidden="true" className="h-5 w-5" />
                </span>
                <p className="text-base font-semibold text-slate-100">FraudGuard AI</p>
              </div>
              <p className="mt-3 text-sm font-medium text-slate-300">{TAGLINE}</p>
            </div>

            <span className="inline-flex items-center gap-1.5 rounded-full border border-line bg-elevated px-2.5 py-1 text-[11px] font-medium text-slate-400">
              <Lock aria-hidden="true" className="h-3 w-3" />
              Secure analyst access
            </span>
            <h2 className="mt-4 text-2xl font-semibold tracking-tight text-slate-50">Welcome to FraudGuard AI</h2>
            <p className="mt-1 text-sm text-slate-400">Access the fraud investigation console to review flagged transactions.</p>

            <div className="mt-8 space-y-3">
              {clerkEnabled ? (
                <LoginClerkButton />
              ) : (
                <Link
                  className="flex w-full items-center justify-center gap-2 rounded-lg bg-brand px-3.5 py-2.5 text-sm font-semibold text-slate-950 transition-colors hover:bg-brand-bright"
                  href="/dashboard"
                >
                  Enter Analyst Workspace
                  <ArrowRight aria-hidden="true" className="h-4 w-4" />
                </Link>
              )}
              <p className="text-center text-xs text-slate-500">
                {clerkEnabled
                  ? "Authentication is managed by Clerk."
                  : "Running in local analyst mode — no credentials required."}
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  );
}
