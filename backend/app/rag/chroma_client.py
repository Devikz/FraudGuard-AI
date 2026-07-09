from __future__ import annotations

from typing import Any, Optional

from app.core.config import get_settings


def get_chroma_client() -> Optional[Any]:
    """Return a ChromaDB HTTP client when configured, otherwise demo fallback."""

    settings = get_settings()
    if not settings.chroma_configured:
        return None

    try:
        import chromadb

        return chromadb.HttpClient(host=settings.chroma_host, port=settings.chroma_port)
    except Exception:
        return None
