from __future__ import annotations

import hashlib
from pathlib import Path
from typing import Any

from app.rag.chroma_client import get_chroma_client

COLLECTIONS = [
    "fraud_cases",
    "bank_policies",
    "merchant_risk_profiles",
    "analyst_notes",
]


def load_sample_documents() -> list[dict[str, str]]:
    docs_path = Path(__file__).parent / "sample_docs"
    documents: list[dict[str, str]] = []
    for path in sorted(docs_path.glob("*.md")):
        documents.append(
            {
                "source": path.name,
                "content": path.read_text(encoding="utf-8"),
                "collection": _collection_for_file(path.name),
            }
        )
    return documents


def embed_text(text: str, dimensions: int = 32) -> list[float]:
    """Return a deterministic local embedding for demo Chroma retrieval.

    This keeps local RAG verification self-contained and avoids external
    embedding APIs while preserving Chroma's query shape.
    """

    buckets = [0.0 for _ in range(dimensions)]
    for token in text.lower().split():
        digest = hashlib.sha256(token.encode("utf-8")).digest()
        index = digest[0] % dimensions
        weight = 1.0 + (digest[1] / 255.0)
        buckets[index] += weight

    norm = sum(value * value for value in buckets) ** 0.5 or 1.0
    return [round(value / norm, 6) for value in buckets]


def ingest_sample_documents(client: Any | None = None) -> dict[str, int]:
    """Create local Chroma collections and upsert bundled sample documents."""

    chroma = client or get_chroma_client()
    if chroma is None:
        return {collection: 0 for collection in COLLECTIONS}

    counts = {collection: 0 for collection in COLLECTIONS}
    for collection_name in COLLECTIONS:
        chroma.get_or_create_collection(name=collection_name, metadata={"source": "fraudguard_sample_docs"})

    for document in load_sample_documents():
        collection = chroma.get_or_create_collection(name=document["collection"])
        collection.upsert(
            ids=[document["source"]],
            documents=[document["content"]],
            metadatas=[{"source": document["source"], "collection": document["collection"]}],
            embeddings=[embed_text(document["content"])],
        )
        counts[document["collection"]] += 1

    return counts


if __name__ == "__main__":
    result = ingest_sample_documents()
    print("ingested_collections=" + ",".join(f"{key}:{value}" for key, value in sorted(result.items())))


def _collection_for_file(filename: str) -> str:
    if "policy" in filename:
        return "bank_policies"
    if "merchant" in filename:
        return "merchant_risk_profiles"
    if "analyst" in filename:
        return "analyst_notes"
    return "fraud_cases"
