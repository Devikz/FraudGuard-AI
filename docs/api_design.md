# API Design

All application endpoints are served by the FastAPI backend.

## Health

- `GET /health`: service health check.
- `GET /api/status`: API status, feature flags, and integration readiness.

## Transactions

- `GET /api/transactions`: list suspicious transactions.
- `GET /api/transactions/{transaction_id}`: get one transaction.
- `POST /api/transactions/score`: score transaction features with the fraud model service. When trained artifacts are present, responses use model version `ieee-cis-v1`.

## Investigations

- `GET /api/investigations`: list investigation summaries.
- `GET /api/investigations/{investigation_id}`: get one investigation.
- `POST /api/investigations/run`: score a transaction, run agents, retrieve context, generate a report, and return a final recommendation.

## Analyst Actions

- `POST /api/cases/{case_id}/approve`
- `POST /api/cases/{case_id}/block`
- `POST /api/cases/{case_id}/verify`
- `POST /api/cases/{case_id}/escalate`

Each action stores analyst feedback and updates the related case status in the local or configured database.

## Auth

- `POST /api/auth/sync-user`: Clerk user synchronization placeholder.

## Analytics

- `GET /api/analytics/summary`: queue summary.
- `GET /api/analytics/model-performance`: placeholder model metrics.
- `GET /api/analytics/llm-cost`: placeholder LLM usage/cost metrics.

`/api/analytics/summary` is backed by persisted transactions and investigations. Model-performance and LLM-cost endpoints remain placeholders until labeled evaluation data and provider usage data are connected.

## Example Investigation Request

```json
{
  "transaction": {
    "transaction_id": "txn_001",
    "user_id": "user_1042",
    "amount": 1849.99,
    "merchant": "Apex Electronics",
    "merchant_category": "electronics",
    "transaction_hour": 2,
    "device_type": "new_mobile",
    "user_avg_amount": 210,
    "velocity_24h": 7,
    "is_new_device": true,
    "is_new_merchant": true,
    "previous_fraud_count": 1,
    "country": "US"
  }
}
```

## Example Investigation Response

```json
{
  "investigation_id": "inv_txn_001",
  "transaction_id": "txn_001",
  "fraud_probability": 0.98,
  "risk_level": "high",
  "recommendation": "BLOCK_AND_VERIFY",
  "agent_outputs": [],
  "retrieved_context": [],
  "report": "This transaction is high risk because...",
  "trace_id": "demo-investigation-local",
  "score": {
    "fraud_probability": 0.98,
    "risk_level": "high",
    "model_version": "ieee-cis-v1"
  }
}
```
