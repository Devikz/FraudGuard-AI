import { BrainCircuit, Dot } from "lucide-react";

import { EmptyState } from "@/components/ui/empty-state";
import { RiskBadge } from "@/components/ui/risk-badge";
import { SectionCard } from "@/components/ui/section-card";
import type { AgentFinding } from "@/types";

const accentByRisk: Record<string, string> = {
  critical: "before:bg-rose-500",
  high: "before:bg-orange-500",
  medium: "before:bg-amber-500",
  low: "before:bg-emerald-500"
};

export function AgentFindings({ findings }: { findings: AgentFinding[] }) {
  return (
    <SectionCard
      title="Agent Findings"
      description="Multi-agent investigation report and supporting evidence"
      icon={BrainCircuit}
      action={
        <span className="rounded-full border border-line bg-elevated px-2.5 py-1 text-xs font-medium text-slate-400">
          {findings.length} {findings.length === 1 ? "agent" : "agents"}
        </span>
      }
      bodyClassName="space-y-3"
    >
      {findings.length === 0 ? (
        <EmptyState
          title="No agent findings yet"
          description="Run an investigation to generate multi-agent evidence for this case."
          icon={BrainCircuit}
        />
      ) : (
        findings.map((finding, index) => (
          <article
            className={`relative rounded-lg border border-line bg-elevated/40 p-4 pl-5 before:absolute before:left-0 before:top-4 before:bottom-4 before:w-1 before:rounded-full ${
              accentByRisk[finding.risk_level] ?? "before:bg-slate-500"
            }`}
            key={`${finding.agent_name}-${index}`}
          >
            <div className="flex items-start justify-between gap-3">
              <div className="flex items-center gap-2">
                <span className="flex h-6 w-6 items-center justify-center rounded-md border border-line bg-surface text-[11px] font-semibold text-slate-400">
                  {index + 1}
                </span>
                <h3 className="text-sm font-semibold text-slate-100">{finding.agent_name}</h3>
              </div>
              <RiskBadge level={finding.risk_level} />
            </div>
            <p className="mt-2.5 text-sm leading-relaxed text-slate-300">{finding.summary}</p>
            {finding.evidence.length > 0 ? (
              <ul className="mt-3 space-y-1.5">
                {finding.evidence.map((item, evidenceIndex) => (
                  <li className="flex items-start gap-1.5 text-xs text-slate-400" key={evidenceIndex}>
                    <Dot aria-hidden="true" className="mt-0.5 h-4 w-4 shrink-0 text-slate-600" />
                    <span>{item}</span>
                  </li>
                ))}
              </ul>
            ) : null}
          </article>
        ))
      )}
    </SectionCard>
  );
}
