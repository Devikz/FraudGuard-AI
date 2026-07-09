import { Database, FileText } from "lucide-react";

import { EmptyState } from "@/components/ui/empty-state";
import { SectionCard } from "@/components/ui/section-card";
import type { RetrievedContext } from "@/types";

export function RetrievedContextList({ context }: { context: RetrievedContext[] }) {
  return (
    <SectionCard
      title="Retrieved Historical Context"
      description="Policy and prior-case references from the knowledge base"
      icon={Database}
      bodyClassName="space-y-3"
    >
      {context.length === 0 ? (
        <EmptyState
          title="No retrieved context"
          description="Relevant policies and historical fraud cases will appear here after retrieval."
          icon={Database}
        />
      ) : (
        context.map((item, index) => {
          const relevance = item.score ?? 0;
          return (
            <article className="rounded-lg border border-line bg-elevated/40 p-4" key={`${item.collection}-${index}`}>
              <div className="flex items-start justify-between gap-3">
                <div className="flex items-start gap-2.5">
                  <span className="mt-0.5 flex h-8 w-8 items-center justify-center rounded-md border border-line bg-surface text-slate-400">
                    <FileText aria-hidden="true" className="h-4 w-4" />
                  </span>
                  <div>
                    <h3 className="font-mono text-sm font-semibold text-slate-200">{item.source}</h3>
                    <p className="text-xs text-slate-500">{item.collection}</p>
                  </div>
                </div>
                <div className="shrink-0 text-right">
                  <p className="text-[10px] font-semibold uppercase tracking-wide text-slate-500">Relevance</p>
                  <p className="text-sm font-semibold tabular-nums text-brand-bright">{relevance.toFixed(2)}</p>
                </div>
              </div>
              <p className="mt-3 text-sm leading-relaxed text-slate-400">{item.content}</p>
            </article>
          );
        })
      )}
    </SectionCard>
  );
}
