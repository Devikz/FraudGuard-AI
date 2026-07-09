# FraudGuard AI Demo Walkthrough

This walkthrough is designed for a recruiter, portfolio review, or technical interview.

## 1. Start The App

Open two terminals.

Backend:

```bash
cd backend
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
uvicorn app.main:app --reload
```

Frontend:

```bash
cd frontend
npm install
npm run dev
```

Open:

- Frontend: `http://localhost:3000`
- API docs: `http://localhost:8000/docs`

The demo runs without secrets. If optional integrations are not configured, FraudGuard AI uses local fallbacks: SQLite persistence, demo analyst mode, seeded transactions, deterministic agent outputs, and local context retrieval.

## 2. Dashboard

Open `/dashboard`.

Talk track:

- "This is the analyst queue for suspicious transactions."
- "The dashboard summarizes open cases, high-risk cases, blocked amount, average score, and decision counts."
- "The queue is backed by persisted local data, not just static UI cards."

## 3. Case Investigation

Open `txn_001` from the investigation queue or go directly to `/cases/txn_001`.

Talk track:

- "The top card shows the fraud probability and model version."
- "The transaction details show merchant, amount, country, device, velocity, and previous fraud context."
- "The model score is paired with agent findings, so the analyst can understand why the case is risky."
- "Retrieved context links the decision to policy and similar historical fraud cases."

Strong signals to point out:

- High transaction amount relative to the user's average.
- New device and unusual transaction hour.
- Elevated merchant category risk.
- Policy recommendation to block or verify high-risk card-not-present activity.

## 4. Analyst Decision

Use one of the action buttons: approve, block, verify, or escalate.

Talk track:

- "This turns the AI output into a human-owned workflow."
- "The analyst action is persisted and updates the case state."
- "The system supports decision accountability rather than autonomous blocking."

## 5. Analytics

Open `/analytics`.

Talk track:

- "Analytics summarizes risk distribution, score distribution, and analyst decisions."
- "This is the operational view a fraud lead would use to understand queue health."

## 6. Dataset And Model Note

FraudGuard AI uses the IEEE-CIS Fraud Detection dataset locally for model training. Raw Kaggle CSVs are not included in the repository. Generated model artifacts are also ignored, so each reviewer can run the app safely without downloading private or licensed data.

## 7. Suggested Demo Close

"FraudGuard AI demonstrates the full path from fraud alert to analyst decision: model scoring, evidence generation, policy retrieval, explainable recommendations, persistence, and a polished dashboard. It is intentionally local-first and GitHub-safe, with optional hooks for production services."
