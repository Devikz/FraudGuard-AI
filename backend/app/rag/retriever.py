from app.rag.chroma_client import get_chroma_client
from app.rag.ingest import COLLECTIONS, embed_text, ingest_sample_documents, load_sample_documents
from app.schemas.investigation import RetrievedContext
from app.schemas.transaction import FraudScoreResponse, TransactionScoreRequest


class ContextRetriever:
    """Retrieve context from local Chroma when configured, with sample fallback."""

    def retrieve(
        self,
        transaction: TransactionScoreRequest,
        score: FraudScoreResponse,
        limit: int = 4,
    ) -> list[RetrievedContext]:
        chroma_results = self._retrieve_from_chroma(transaction, score, limit)
        if chroma_results:
            return chroma_results
        return self._retrieve_from_sample_docs(transaction, score, limit)

    def _retrieve_from_chroma(
        self,
        transaction: TransactionScoreRequest,
        score: FraudScoreResponse,
        limit: int,
    ) -> list[RetrievedContext]:
        client = get_chroma_client()
        if client is None:
            return []

        try:
            ingest_sample_documents(client)
            query = " ".join(
                [
                    transaction.merchant_category,
                    transaction.country,
                    transaction.device_type,
                    score.risk_level,
                    "new device" if transaction.is_new_device else "known device",
                    "new merchant" if transaction.is_new_merchant else "known merchant",
                ]
            )
            query_embedding = embed_text(query)
            candidates: list[RetrievedContext] = []

            for collection_name in COLLECTIONS:
                collection = client.get_or_create_collection(name=collection_name)
                results = collection.query(
                    query_embeddings=[query_embedding],
                    n_results=max(1, min(limit, 4)),
                    include=["documents", "metadatas", "distances"],
                )
                documents = results.get("documents", [[]])[0]
                metadatas = results.get("metadatas", [[]])[0]
                distances = results.get("distances", [[]])[0]
                for document, metadata, distance in zip(documents, metadatas, distances):
                    candidates.append(
                        RetrievedContext(
                            source=str(metadata.get("source", "chroma_sample_doc")),
                            collection=str(metadata.get("collection", collection_name)),
                            content=" ".join(str(document).split())[:600],
                            score=round(1 / (1 + float(distance)), 2),
                        )
                    )

            candidates.sort(key=lambda item: item.score or 0, reverse=True)
            return candidates[:limit]
        except Exception:
            return []

    def _retrieve_from_sample_docs(
        self,
        transaction: TransactionScoreRequest,
        score: FraudScoreResponse,
        limit: int,
    ) -> list[RetrievedContext]:
        keywords = {
            transaction.merchant_category.lower(),
            transaction.country.lower(),
            "high" if score.risk_level == "high" else score.risk_level,
            "new device" if transaction.is_new_device else "known device",
            "new merchant" if transaction.is_new_merchant else "known merchant",
        }
        ranked = []
        for document in load_sample_documents():
            content = document["content"].lower()
            matches = sum(1 for keyword in keywords if keyword and keyword in content)
            if matches or document["collection"] in {"bank_policies", "fraud_cases"}:
                ranked.append((matches, document))

        ranked.sort(key=lambda item: item[0], reverse=True)
        return [
            RetrievedContext(
                source=document["source"],
                collection=document["collection"],
                content=" ".join(document["content"].split())[:600],
                score=round(0.55 + min(matches * 0.1, 0.4), 2),
            )
            for matches, document in ranked[:limit]
        ]
