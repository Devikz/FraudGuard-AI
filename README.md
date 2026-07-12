# FraudGuard AI

**An Agentic AI Platform for Real-Time Financial Fraud Investigation**

## Overview

FraudGuard AI is a full-stack fraud investigation platform that helps analysts move from suspicious transaction alerts to evidence-backed decisions. It combines transaction risk scoring, multi-agent investigation output, retrieved policy context, and analyst actions in a polished dashboard. The project is designed to show how AI can support fraud operations without replacing human review. It runs locally with safe fallback modes, while optional services can be connected with user-provided keys. The result is a practical, recruiter-friendly demonstration of applied AI, ML, backend engineering, and product-focused frontend design.

## Key Features

- Real-time fraud investigation dashboard with priority cases and risk summaries.
- Case detail workflow with fraud probability, transaction context, agent findings, and retrieved evidence.
- Multi-agent investigation pipeline for transaction, user, device, location, merchant, compliance, and decision signals.
- Analyst decision actions for approve, block, verify, and escalate.
- Local persistence for transactions, scores, investigations, agent outputs, and analyst feedback.
- PyTorch-based risk model with preprocessing for tabular fraud data.
- Local demo mode with optional OpenAI, Clerk, ChromaDB, LangSmith, and PostgreSQL integrations.

## Tech Stack

| Layer | Technology |
| --- | --- |
| Frontend | Next.js, TypeScript, Tailwind CSS |
| Backend | FastAPI, Pydantic, SQLAlchemy |
| Machine Learning | PyTorch, scikit-learn, pandas |
| Data | SQLite locally, PostgreSQL-ready |
| AI Workflow | Multi-agent orchestration, optional OpenAI reports |
| Retrieval | Local policy/history context, ChromaDB-ready |
| DevOps | Docker Compose, GitHub Actions |

## Architecture

```text
Analyst Dashboard
  -> FastAPI Backend
  -> Risk Scoring Service
  -> Agent Investigation Workflow
  -> Retrieved Policy & Historical Context
  -> Analyst Decision Actions
  -> Local or Configured Database
```

## Dataset & Model

The model is trained with the IEEE-CIS Fraud Detection dataset. Raw Kaggle CSV files are not included in this repository and must be downloaded separately under Kaggle's competition terms. In the product UI, the scoring layer is presented as **Risk Engine v1**.

Validation metrics from the trained model:

| Metric | Score |
| --- | ---: |
| Precision | 0.2458 |
| Recall | 0.8076 |
| F1 | 0.3769 |
| ROC-AUC | 0.9325 |
| PR-AUC | 0.6648 |

## Local Setup

Backend:

```bash
cd backend
uv run python -m pytest -q
uv run python -m uvicorn app.main:app --host 127.0.0.1 --port 8000
```

Frontend:

```bash
cd frontend
npm install
npm run dev
```

Open:

```text
http://localhost:3000
```

## Environment Setup

Copy `.env.example` to `.env` and fill optional keys only if you want live integrations. Blank values are supported for local fallback mode where available. Never commit `.env`.

## Dataset Setup

Download the IEEE-CIS Fraud Detection CSVs from Kaggle and place them in:

```text
ml/data/ieee-cis/
```

The CSV files are gitignored and are not part of the repository.

## Demo Flow

1. Start the backend and frontend.
2. Open the landing page.
3. Enter the Analyst Workspace.
4. Open the Priority Case.
5. Review fraud probability, agent findings, retrieved context, and analyst decision actions.

## Screenshots

Screenshots coming soon.

## Roadmap

- Live OpenAI report verification.
- LangSmith trace verification.
- Local Chroma service verification.
- Clerk production auth verification.
- Deployment and demo video.

## License

License to be added.
