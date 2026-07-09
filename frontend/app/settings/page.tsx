import { CheckCircle2, Info, Wrench } from "lucide-react";

import { Badge } from "@/components/ui/badge";
import { PageHeader } from "@/components/ui/page-header";
import { SectionCard } from "@/components/ui/section-card";

const systemStatus = [
  { label: "Local persistence", detail: "Investigations and analyst actions are stored locally", ready: true },
  { label: "Analyst action endpoints", detail: "Approve, block, verify, and escalate", ready: true },
  { label: "Investigation pipeline", detail: "Scoring and multi-agent analysis", ready: true }
];

export default function SettingsPage() {
  return (
    <div className="max-w-3xl space-y-6">
      <PageHeader
        eyebrow="Internal"
        title="Internal Diagnostics"
        description="Local development status. This page is not part of the analyst workspace."
        actions={<Badge tone="neutral">Internal diagnostics</Badge>}
      />

      <SectionCard title="System Status" description="Availability of core platform services" icon={Wrench} bodyClassName="p-0">
        <ul className="divide-y divide-line">
          {systemStatus.map((item) => (
            <li className="flex items-center justify-between gap-3 px-5 py-3.5" key={item.label}>
              <div>
                <p className="text-sm font-medium text-slate-200">{item.label}</p>
                <p className="text-xs text-slate-500">{item.detail}</p>
              </div>
              <div className="inline-flex items-center gap-1.5 rounded-full border border-emerald-500/25 bg-emerald-500/10 px-2.5 py-1 text-xs font-semibold text-emerald-300">
                <CheckCircle2 aria-hidden="true" className="h-3.5 w-3.5" />
                {item.ready ? "Operational" : "Unavailable"}
              </div>
            </li>
          ))}
        </ul>
      </SectionCard>

      <p className="flex items-start gap-2 rounded-lg border border-line bg-surface px-4 py-3 text-xs text-slate-500">
        <Info aria-hidden="true" className="mt-0.5 h-3.5 w-3.5 shrink-0" />
        Internal diagnostics for local development.
      </p>
    </div>
  );
}
