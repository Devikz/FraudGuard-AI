# FraudGuard AI

**Real-time AI fraud investigation console for analyst review.**

FraudGuard AI is a full-stack portfolio project that turns suspicious transaction alerts into explainable fraud investigations. It combines a PyTorch model trained locally on the IEEE-CIS Fraud Detection dataset, a FastAPI scoring and investigation backend, and a polished Next.js analyst dashboard with local persistence and safe fallbacks for optional cloud services.

## Problem

Fraud teams often receive a score without enough context to decide what to do next. Analysts still need to inspect transaction behavior, device and merchant signals, policy references, and similar historical cases before approving, blocking, verifying, or escalating a transaction.

## What It Does

- Scores transaction risk with a trained `ieee-cis-v1` PyTorch model when artifacts are available.
- Runs a structured multi-agent investigation over transaction, user, device, location, merchant, historical, compliance, and decision signals.
- Retrieves local policy and historical fraud context for analyst evidence.
- Persists transactions, fraud scores, investigations, agent findings, and analyst decisions.
- Presents the workflow in a recruiter-friendly dashboard and case detail UI.

## Architecture

```text
Next.js dashboard
  -> FastAPI API
  -> PyTorch fraud scoring service
  -> Agent investigation workflow
  -> Local RAG/policy context
  -> SQLite by default, PostgreSQL-ready
  -> Optional OpenAI, Clerk, ChromaDB, and LangSmith integrations
```

## Tech Stack

| Area | Tools |
| --- | --- |
| Frontend | Next.js App Router, TypeScript, Tailwind CSS, lucide-react |
| Backend | FastAPI, Pydantic, SQLAlchemy |
| ML | PyTorch, scikit-learn, pandas, joblib |
| Data | SQLite local default, PostgreSQL/Supabase-ready |
| AI Workflow | Deterministic multi-agent orchestration, optional OpenAI reports |
| Retrieval | Local policy/history context, ChromaDB-ready scaffold |
| Auth | Local demo analyst mode, optional Clerk |
| Observability | Optional LangSmith tracing |
| DevOps | Docker Compose, GitHub Actions |

## Key Features

- Investigation dashboard with case queue, risk summaries, and analyst decision metrics.
- Case detail page with fraud probability, model version, transaction details, agent evidence, retrieved context, and recommended action.
- Analyst actions for approve, block, verify, and escalate.
- IEEE-CIS training pipeline with numeric/categorical preprocessing and fraud-appropriate metrics.
- Local-first operation with no required secrets for demo mode.
- GitHub-safe data handling: raw Kaggle CSVs, local DBs, generated model artifacts, virtual environments, caches, and build output are ignored.

## Dataset

FraudGuard AI uses the IEEE-CIS Fraud Detection dataset locally for real-world model training. The raw Kaggle CSV files are not included in this repository. Download them from Kaggle after accepting the competition rules and place them under:

```text
ml/data/ieee-cis/
```

Expected local files:

```text
train_transaction.csv
train_identity.csv
test_transaction.csv
test_identity.csv
```

The training pipeline left-joins `train_transaction.csv` with `train_identity.csv` on `TransactionID`, uses `isFraud` as the target, and excludes `TransactionID` as a predictive feature. Existing synthetic/mock data remains only for local UI demo and fallback testing.

## AI/ML

The ML pipeline builds preprocessing for numeric features, categorical features, and missing values, then trains a PyTorch MLP fraud classifier. Evaluation uses precision, recall, F1-score, ROC-AUC, PR-AUC, and a confusion matrix because fraud data is highly imbalanced.

Generated artifacts are saved locally under `ml/models/` and are intentionally ignored by Git:

```text
fraud_mlp_v1.pt
fraud_preprocessor_v1.joblib
fraud_features_v1.json
fraud_mlp_v1_metrics.json
```

## Demo Workflow

1. Open the dashboard and review the suspicious transaction queue.
2. Select a case such as `txn_001`.
3. Review the fraud score, model version, transaction details, agent findings, and retrieved policy/history context.
4. Apply an analyst action: approve, block, verify, or escalate.
5. Check analytics for queue and decision summaries.

See [DEMO.md](./DEMO.md) for a guided walkthrough.

## Local Setup

### Backend

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Backend docs: `http://localhost:8000/docs`

### Frontend

```bash
cd frontend
npm install
npm run dev
```

Frontend app: `http://localhost:3000`

### Train The Model

From the repository root, after adding the IEEE-CIS CSVs locally:

```bash
backend/.venv/bin/python -m ml.train_model
```

Quick smoke run:

```bash
backend/.venv/bin/python -m ml.train_model --sample-rows 5000 --epochs 2
```

### Docker

```bash
docker compose up --build
```

## Environment Variables

Use `.env.example` as the public template. Keep all real values in a local `.env` file or hosting-provider secret manager. Local demo mode works with blank values.

Common optional variables:

- `DATABASE_URL`
- `OPENAI_API_KEY`
- `CLERK_SECRET_KEY`
- `NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY`
- `NEXT_PUBLIC_API_BASE_URL`
- `LANGSMITH_TRACING`
- `LANGSMITH_ENDPOINT`
- `LANGSMITH_API_KEY`
- `LANGSMITH_PROJECT`
- `CHROMA_HOST`
- `CHROMA_PORT`

## Security And Data Handling

- Real `.env` files are ignored and must not be committed.
- Raw IEEE-CIS CSVs are ignored and must be downloaded locally by each user.
- Generated model artifacts are ignored.
- Local database files, virtual environments, dependency folders, caches, logs, and frontend build output are ignored.
- OpenAI, Clerk, ChromaDB, PostgreSQL, and LangSmith are optional; safe local fallbacks keep the demo runnable without secrets.

## Known Limitations

- The included model is a portfolio baseline, not a production fraud system.
- Seed transactions are synthetic demo records; IEEE-CIS is used for local model training and scoring artifacts.
- Authentication is optional in demo mode and not enforced as a production security boundary.
- ChromaDB, OpenAI, Clerk, PostgreSQL, and LangSmith require local configuration for live integrations.
- The app is prepared for GitHub release, not production deployment hardening.

## Roadmap

- Add stronger tabular models and calibration.
- Add richer model monitoring and drift checks.
- Expand analyst audit trails and review queues.
- Add production-grade auth enforcement.
- Add hosted database migration playbooks.
- Add screenshots and a short demo video for the project README.
