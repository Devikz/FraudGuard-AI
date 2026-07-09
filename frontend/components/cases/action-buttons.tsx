"use client";

import { Ban, CheckCircle2, Scale, SearchCheck, Siren } from "lucide-react";
import { useRouter } from "next/navigation";
import { useState } from "react";

import { Button } from "@/components/ui/button";
import { SectionCard } from "@/components/ui/section-card";
import { recordCaseAction } from "@/lib/api";
import type { AnalystAction } from "@/types";

export function ActionButtons({ caseId }: { caseId: string }) {
  const router = useRouter();
  const [pendingAction, setPendingAction] = useState<AnalystAction | null>(null);
  const [message, setMessage] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);

  const handleAction = async (action: AnalystAction) => {
    setPendingAction(action);
    setMessage(null);
    setError(null);

    try {
      const result = await recordCaseAction(caseId, action, `Analyst selected ${action} from the case detail page.`);
      setMessage(`${result.action.toUpperCase()} recorded · case status: ${result.status.replace(/_/g, " ")}.`);
      router.refresh();
    } catch {
      setError(`Could not record ${action}. Confirm the backend service is running.`);
    } finally {
      setPendingAction(null);
    }
  };

  const busy = Boolean(pendingAction);

  return (
    <SectionCard title="Analyst Decision" description="Record an outcome for this investigation" icon={Scale}>
      <div className="grid grid-cols-2 gap-2">
        <Button disabled={busy} icon={CheckCircle2} onClick={() => handleAction("approve")} tone="success">
          {pendingAction === "approve" ? "Saving…" : "Approve"}
        </Button>
        <Button disabled={busy} icon={Ban} onClick={() => handleAction("block")} tone="danger">
          {pendingAction === "block" ? "Saving…" : "Block"}
        </Button>
        <Button disabled={busy} icon={SearchCheck} onClick={() => handleAction("verify")} tone="primary">
          {pendingAction === "verify" ? "Saving…" : "Verify"}
        </Button>
        <Button disabled={busy} icon={Siren} onClick={() => handleAction("escalate")} tone="neutral">
          {pendingAction === "escalate" ? "Saving…" : "Escalate"}
        </Button>
      </div>

      {message ? (
        <p className="mt-3 rounded-lg border border-emerald-500/20 bg-emerald-500/10 px-3 py-2 text-xs font-medium text-emerald-300">
          {message}
        </p>
      ) : null}
      {error ? (
        <p className="mt-3 rounded-lg border border-rose-500/20 bg-rose-500/10 px-3 py-2 text-xs font-medium text-rose-300">
          {error}
        </p>
      ) : null}
    </SectionCard>
  );
}
