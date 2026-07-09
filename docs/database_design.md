# Database Design

FraudGuard AI uses SQLAlchemy models with a local SQLite default and PostgreSQL/Supabase-compatible deployment path.

## Tables

### users

Stores analyst identities synced from Clerk.

### transactions

Stores suspicious transaction alerts and transaction-level features used by the fraud model and agents.

### fraud_scores

Stores model output, including fraud probability, risk level, model version, and feature snapshot.

### investigations

Stores the end-to-end investigation result, recommendation, report, retrieved context, and optional trace ID.

### agent_outputs

Stores structured output from each investigation agent.

### analyst_feedback

Stores analyst decisions and notes, including approve, block, verify, and escalate actions.

## Relationship Summary

- A user can create many feedback records.
- A transaction can have many fraud scores and investigations.
- An investigation can have many agent outputs.
- Feedback can reference an investigation and the analyst who made the decision.

## Persistence Mode

The app creates local SQLite tables automatically when no database URL is configured. This makes the product functional without external keys: transactions are seeded once, investigations are persisted, fraud scores are stored, agent outputs are attached to investigations, and analyst actions are saved as feedback.

For production-style environments, configure PostgreSQL or Supabase-compatible PostgreSQL and run Alembic migrations:

```bash
cd backend
alembic upgrade head
```
