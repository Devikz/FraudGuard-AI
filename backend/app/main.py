from contextlib import asynccontextmanager
from collections.abc import AsyncGenerator

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import analytics, auth, cases, investigations, status, transactions
from app.core.config import get_settings
from app.db.init_db import init_database

settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    init_database()
    yield


app = FastAPI(
    title="FraudGuard AI API",
    description="FastAPI backend for real-time fraud investigation workflows.",
    version="0.1.0",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.get("/health", tags=["health"])
def health_check() -> dict[str, str]:
    return {"status": "ok", "service": "fraudguard-api"}


app.include_router(status.router, prefix="/api", tags=["status"])
app.include_router(auth.router, prefix="/api/auth", tags=["auth"])
app.include_router(transactions.router, prefix="/api/transactions", tags=["transactions"])
app.include_router(investigations.router, prefix="/api/investigations", tags=["investigations"])
app.include_router(cases.router, prefix="/api/cases", tags=["cases"])
app.include_router(analytics.router, prefix="/api/analytics", tags=["analytics"])
