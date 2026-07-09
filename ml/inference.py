from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import joblib
import pandas as pd
import torch
from torch import nn

MODEL_VERSION = "ieee-cis-v1"
MODEL_DIR = Path(__file__).parent / "models"
MODEL_PATH = MODEL_DIR / "fraud_mlp_v1.pt"
PREPROCESSOR_PATH = MODEL_DIR / "fraud_preprocessor_v1.joblib"
FEATURE_LIST_PATH = MODEL_DIR / "fraud_features_v1.json"

CATEGORY_MAP = {
    "grocery": 0.1,
    "utilities": 0.15,
    "electronics": 0.75,
    "travel": 0.7,
    "gift_cards": 0.9,
    "crypto": 0.95,
    "gaming": 0.65,
}
DEVICE_MAP = {
    "known_mobile": 0.1,
    "mobile": 0.2,
    "web": 0.25,
    "new_mobile": 0.85,
    "new_device": 0.9,
}


class FraudMLP(nn.Module):
    """MLP used for IEEE-CIS tabular fraud scoring.

    The model returns logits. Training applies `BCEWithLogitsLoss`; inference
    applies sigmoid to convert logits into fraud probabilities.
    """

    def __init__(self, input_size: int = 9) -> None:
        super().__init__()
        hidden_size = max(32, min(256, input_size // 2))
        self.network = nn.Sequential(
            nn.Linear(input_size, hidden_size),
            nn.ReLU(),
            nn.Dropout(0.2),
            nn.Linear(hidden_size, max(16, hidden_size // 2)),
            nn.ReLU(),
            nn.Linear(max(16, hidden_size // 2), 1),
        )

    def forward(self, features: torch.Tensor) -> torch.Tensor:
        return self.network(features)


def artifacts_available() -> bool:
    return MODEL_PATH.exists() and PREPROCESSOR_PATH.exists() and FEATURE_LIST_PATH.exists()


def risk_level(probability: float) -> str:
    if probability >= 0.75:
        return "high"
    if probability >= 0.45:
        return "medium"
    return "low"


def _heuristic_probability(payload: dict[str, Any]) -> float:
    """Fallback for local UI seed records that do not use IEEE-CIS columns."""

    amount = float(payload.get("amount", payload.get("TransactionAmt", 0)))
    user_avg_amount = max(float(payload.get("user_avg_amount", 100)), 1.0)
    amount_ratio = amount / user_avg_amount
    probability = 0.08
    probability += min(amount_ratio / 10, 0.35)
    probability += min(float(payload.get("velocity_24h", 1)) / 20, 0.18)
    probability += 0.15 if payload.get("is_new_device", False) else 0
    probability += 0.12 if payload.get("is_new_merchant", False) else 0
    probability += 0.08 if int(payload.get("transaction_hour", 12)) <= 5 else 0
    probability += 0.08 if str(payload.get("country", "US")).upper() not in {"US", "USA"} else 0
    probability += min(int(payload.get("previous_fraud_count", 0)) * 0.08, 0.16)
    return round(min(probability, 0.99), 4)


def _payload_to_ieee_frame(payload: dict[str, Any]) -> pd.DataFrame:
    feature_config = json.loads(FEATURE_LIST_PATH.read_text(encoding="utf-8"))
    numeric_features = feature_config["numeric_features"]
    categorical_features = feature_config["categorical_features"]
    feature_names = numeric_features + categorical_features
    row = {feature: payload.get(feature) for feature in feature_names}

    # Allow the existing API schema to map into the most important IEEE-CIS
    # transaction fields when scoring local UI records.
    aliases = {
        "TransactionAmt": payload.get("TransactionAmt", payload.get("amount")),
        "ProductCD": payload.get("ProductCD", payload.get("merchant_category")),
        "card4": payload.get("card4", payload.get("device_type")),
    }
    for key, value in aliases.items():
        if key in row and row[key] is None:
            row[key] = value

    frame = pd.DataFrame([row], columns=feature_names)
    for column in numeric_features:
        frame[column] = pd.to_numeric(frame[column], errors="coerce")
    return frame


def _score_with_artifacts(payload: dict[str, Any]) -> float:
    try:
        checkpoint = torch.load(MODEL_PATH, map_location="cpu", weights_only=True)
    except TypeError:
        checkpoint = torch.load(MODEL_PATH, map_location="cpu")
    input_size = int(checkpoint["input_size"])
    model = FraudMLP(input_size=input_size)
    model.load_state_dict(checkpoint["model_state_dict"])
    model.eval()

    preprocessor = joblib.load(PREPROCESSOR_PATH)
    frame = _payload_to_ieee_frame(payload)
    processed = preprocessor.transform(frame)
    features = torch.tensor(processed, dtype=torch.float32)

    with torch.no_grad():
        probability = float(torch.sigmoid(model(features)).item())
    return round(probability, 4)


def score_transaction_features(payload: dict[str, Any]) -> dict[str, Any]:
    if artifacts_available():
        probability = _score_with_artifacts(payload)
        source = "ieee-cis-model"
    else:
        probability = _heuristic_probability(payload)
        source = "fallback-heuristic"

    return {
        "fraud_probability": probability,
        "risk_level": risk_level(probability),
        "model_version": MODEL_VERSION,
        "source": source,
    }


if __name__ == "__main__":
    sample = {
        "TransactionAmt": 1849.99,
        "ProductCD": "W",
        "card4": "visa",
        "addr1": "US",
    }
    print(score_transaction_features(sample))
