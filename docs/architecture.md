# Architecture

FraudGuard AI uses a local-first full-stack architecture built around one FastAPI backend and one Next.js frontend. Optional services can be enabled through environment configuration, but the portfolio demo runs without secrets.

## Runtime Flow

```text
Analyst
  -> Next.js dashboard
  -> Local demo analyst mode or optional Clerk authentication
  -> FastAPI API routes
  -> PyTorch fraud score service (`ieee-cis-v1` when artifacts exist)
  -> Agent orchestrator
  -> Local policy/history retriever or optional ChromaDB
  -> Deterministic report fallback or optional OpenAI report service
  -> SQLite default persistence or PostgreSQL/Supabase
```

## Design Principles

- Keep the MVP explainable and easy to run locally.
- Use safe local fallbacks where live services are not configured.
- Keep OpenAI in an explanation role, not as the fraud score authority.
- Keep analyst decisions human-owned.
- Store enough structured evidence to support audits and future model improvement.

## Key Backend Modules

- `core`: settings and runtime configuration.
- `db`: SQLAlchemy engine/session setup.
- `models`: database tables.
- `schemas`: Pydantic request and response contracts.
- `services`: fraud model, report generation, tracing, and mock data services.
- `agents`: specialized investigation agents and orchestrator.
- `rag`: ChromaDB client, ingestion, retrieval, and sample documents.

## Monitoring

LangSmith configuration is read from environment variables. The MVP includes tracing hooks and returns local demo trace IDs when tracing is not configured.

## Demo Mode

The backend and frontend both include fallback paths. This keeps the project runnable before PostgreSQL, ChromaDB, Clerk, OpenAI, and LangSmith are configured. Live integrations can be enabled through environment variables or deployment-platform secrets.

## Data Flow

1. A transaction enters the API through `POST /api/investigations/run`.
2. The fraud model service scores the transaction.
3. The retriever returns similar fraud cases, policies, and merchant notes.
4. Specialized agents generate structured findings.
5. The decision agent recommends approve, block, verify, or escalate.
6. The report service generates an analyst-facing explanation.
7. Analyst action endpoints record the final human decision contract.
