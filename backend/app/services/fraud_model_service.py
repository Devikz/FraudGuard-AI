from __future__ import annotations

import sys
from pathlib import Path
from typing import Any, Optional

from app.schemas.transaction import FraudScoreResponse, TransactionScoreRequest


PROJECT_ROOT = Path(__file__).resolve().parents[3]
if str(PROJECT_ROOT) not in sys.path:
    sys.path.append(str(PROJECT_ROOT))


def _risk_level(probability: float) -> str:
    if probability >= 0.75:
        return "high"
    if probability >= 0.45:
        return "medium"
    return "low"


def _fallback_score(features: TransactionScoreRequest) -> float:
    """Explainable heuristic used when a trained PyTorch model is unavailable."""

    amount_ratio = features.amount / max(features.user_avg_amount, 1.0)
    score = 0.08
    score += min(amount_ratio / 10, 0.35)
    score += min(features.velocity_24h / 20, 0.18)
    score += 0.15 if features.is_new_device else 0
    score += 0.12 if features.is_new_merchant else 0
    score += min(features.previous_fraud_count * 0.08, 0.16)
    score += 0.08 if features.transaction_hour <= 5 else 0
    score += 0.08 if features.country.upper() not in {"US", "USA"} else 0
    return round(min(score, 0.99), 4)


class FraudModelService:
    """Wraps PyTorch inference with a deterministic fallback for local demos."""

    model_version = "v1"

    def score_transaction(self, features: TransactionScoreRequest) -> FraudScoreResponse:
        probability = self._score_with_ml_module(features)
        if probability is None:
            probability = _fallback_score(features)

        return FraudScoreResponse(
            fraud_probability=probability,
            risk_level=_risk_level(probability),
            model_version=self.model_version,
        )

    def _score_with_ml_module(self, features: TransactionScoreRequest) -> Optional[float]:
        try:
            from ml.inference import score_transaction_features
        except Exception:
            return None

        payload: dict[str, Any] = features.model_dump()
        result = score_transaction_features(payload)
        self.model_version = result.get("model_version", self.model_version)
        return float(result["fraud_probability"])
