# Agent Workflow

The MVP uses a simple LangGraph-ready workflow that can run without external services.

## Agents

- Transaction Agent: evaluates amount, velocity, and spending pattern anomalies.
- User Behavior Agent: checks customer history and normal merchant/location patterns.
- Device Agent: evaluates new devices, browser changes, and suspicious IP signals.
- Location Agent: checks impossible travel and unusual geography.
- Merchant Agent: evaluates merchant category, merchant history, and chargeback risk.
- Historical Case Agent: summarizes similar fraud patterns from retrieval context.
- Compliance Agent: maps evidence to policy and verification requirements.
- Decision Agent: aggregates evidence and recommends approve, block, verify, or escalate.

## Output Contract

```json
{
  "agent_name": "Transaction Agent",
  "risk_level": "high",
  "summary": "Transaction amount is unusually high.",
  "evidence": ["Amount is 8x higher than user average."]
}
```

## Orchestration

The orchestrator runs agents in a deterministic order, passes retrieved context to the historical and compliance agents, and returns a combined recommendation. The code is structured so a real LangGraph state graph can replace the local orchestrator without changing API response contracts.

## Recommendation Rules

- `BLOCK_AND_VERIFY`: very high model score or multiple high-risk agent findings.
- `ESCALATE`: elevated model score or at least one high-risk agent finding.
- `VERIFY`: medium model score or multiple medium-risk agent findings.
- `APPROVE`: low model score and limited supporting risk evidence.
