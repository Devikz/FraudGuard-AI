from fastapi import APIRouter

from app.core.config import get_settings

router = APIRouter()


@router.get("/status")
def api_status() -> dict:
    settings = get_settings()
    return {
        "status": "ok",
        "project": "FraudGuard AI",
        "integrations": {
            "database": settings.database_configured,
            "local_database": not settings.database_configured,
            "openai": settings.openai_configured,
            "chromadb": settings.chroma_configured,
            "langsmith": settings.langsmith_configured,
            "clerk": bool(settings.clerk_secret_key),
        },
        "mode": "local-functional" if not settings.database_configured else "configured",
    }
