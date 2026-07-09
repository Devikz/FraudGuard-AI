# Deployment

## Local Docker

```bash
docker compose up --build
```

Services:

- `backend`: FastAPI app.
- `postgres`: local PostgreSQL database.
- `chromadb`: local ChromaDB vector database.

## Frontend

Recommended deployment target: Vercel.

Common variables:

- `NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY`
- `NEXT_PUBLIC_API_BASE_URL`

## Backend

Recommended deployment targets for the MVP:

- Render
- Railway
- Fly.io

Common variables:

- `DATABASE_URL`
- `OPENAI_API_KEY`
- `LANGSMITH_TRACING`
- `LANGSMITH_ENDPOINT`
- `LANGSMITH_API_KEY`
- `LANGSMITH_PROJECT`
- `CHROMA_HOST`
- `CHROMA_PORT`
- `CLERK_SECRET_KEY`

## Database

Recommended hosted database: Supabase PostgreSQL.

Local development works without Supabase by using the SQLite fallback created by the backend. Hosted deployments should set `DATABASE_URL` and run migrations.

## Notes

Do not commit secrets. Use `.env.example` only for placeholders and configure real secrets through the hosting provider.

Raw IEEE-CIS CSV files and generated model artifacts are not deployed from Git. Download/train them in the target environment or attach artifacts through a private artifact workflow.

## CI

GitHub Actions runs:

- Backend dependency installation and `python -m pytest`.
- Frontend dependency installation, `npm run typecheck`, and a webpack Next.js production build.

The frontend CI job uses blank/demo public configuration for build-time Clerk and API values.
