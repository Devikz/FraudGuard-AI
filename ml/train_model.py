from __future__ import annotations

import argparse
import json
from pathlib import Path
from typing import Optional

import joblib
import pandas as pd
import torch
from sklearn.compose import ColumnTransformer
from sklearn.impute import SimpleImputer
from sklearn.metrics import (
    average_precision_score,
    confusion_matrix,
    f1_score,
    precision_score,
    recall_score,
    roc_auc_score,
)
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler
from torch import nn
from torch.utils.data import DataLoader, TensorDataset

from ml.inference import FEATURE_LIST_PATH, MODEL_PATH, MODEL_VERSION, PREPROCESSOR_PATH, FraudMLP

DATA_DIR = Path(__file__).parent / "data" / "ieee-cis"
TRAIN_TRANSACTION_PATH = DATA_DIR / "train_transaction.csv"
TRAIN_IDENTITY_PATH = DATA_DIR / "train_identity.csv"
TEST_TRANSACTION_PATH = DATA_DIR / "test_transaction.csv"
TEST_IDENTITY_PATH = DATA_DIR / "test_identity.csv"
METRICS_PATH = Path(__file__).parent / "models" / "fraud_mlp_v1_metrics.json"

TARGET_COLUMN = "isFraud"
ID_COLUMN = "TransactionID"


def load_ieee_training_data(
    train_transaction_path: Path = TRAIN_TRANSACTION_PATH,
    train_identity_path: Path = TRAIN_IDENTITY_PATH,
    sample_rows: Optional[int] = None,
) -> pd.DataFrame:
    """Load IEEE-CIS training data using a left join from transactions to identity."""

    if not train_transaction_path.exists() or not train_identity_path.exists():
        missing = [
            str(path)
            for path in [train_transaction_path, train_identity_path]
            if not path.exists()
        ]
        raise FileNotFoundError(f"Missing IEEE-CIS training file(s): {', '.join(missing)}")

    transaction = pd.read_csv(train_transaction_path, nrows=sample_rows)
    identity = pd.read_csv(train_identity_path)
    return transaction.merge(identity, on=ID_COLUMN, how="left")


def split_features_and_target(data: pd.DataFrame) -> tuple[pd.DataFrame, pd.Series, list[str], list[str]]:
    if TARGET_COLUMN not in data.columns:
        raise ValueError(f"{TARGET_COLUMN} is required for training.")

    y = data[TARGET_COLUMN].astype("float32")
    x = data.drop(columns=[TARGET_COLUMN, ID_COLUMN], errors="ignore")
    numeric_features = x.select_dtypes(include=["number", "bool"]).columns.tolist()
    categorical_features = [column for column in x.columns if column not in numeric_features]
    return x, y, numeric_features, categorical_features


def build_preprocessor(numeric_features: list[str], categorical_features: list[str]) -> ColumnTransformer:
    numeric_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="median")),
            ("scaler", StandardScaler()),
        ]
    )
    categorical_pipeline = Pipeline(
        steps=[
            ("imputer", SimpleImputer(strategy="most_frequent")),
            ("onehot", OneHotEncoder(handle_unknown="ignore", sparse_output=False)),
        ]
    )
    return ColumnTransformer(
        transformers=[
            ("num", numeric_pipeline, numeric_features),
            ("cat", categorical_pipeline, categorical_features),
        ],
        remainder="drop",
    )


def _to_tensor(matrix) -> torch.Tensor:
    return torch.tensor(matrix, dtype=torch.float32)


def train_model(
    epochs: int = 8,
    batch_size: int = 1024,
    learning_rate: float = 0.001,
    sample_rows: Optional[int] = None,
) -> dict:
    data = load_ieee_training_data(sample_rows=sample_rows)
    x, y, numeric_features, categorical_features = split_features_and_target(data)

    x_train, x_valid, y_train, y_valid = train_test_split(
        x,
        y,
        test_size=0.2,
        random_state=42,
        stratify=y,
    )

    preprocessor = build_preprocessor(numeric_features, categorical_features)
    x_train_processed = preprocessor.fit_transform(x_train)
    x_valid_processed = preprocessor.transform(x_valid)

    train_dataset = TensorDataset(_to_tensor(x_train_processed), _to_tensor(y_train.to_numpy()).unsqueeze(1))
    train_loader = DataLoader(train_dataset, batch_size=batch_size, shuffle=True)

    model = FraudMLP(input_size=x_train_processed.shape[1])
    positive_count = float(y_train.sum())
    negative_count = float(len(y_train) - positive_count)
    pos_weight = torch.tensor([max(negative_count / max(positive_count, 1.0), 1.0)], dtype=torch.float32)
    loss_fn = nn.BCEWithLogitsLoss(pos_weight=pos_weight)
    optimizer = torch.optim.Adam(model.parameters(), lr=learning_rate)

    for epoch in range(epochs):
        model.train()
        total_loss = 0.0
        for batch_x, batch_y in train_loader:
            optimizer.zero_grad()
            logits = model(batch_x)
            loss = loss_fn(logits, batch_y)
            loss.backward()
            optimizer.step()
            total_loss += loss.item()
        print(f"epoch={epoch + 1} loss={total_loss / max(len(train_loader), 1):.4f}")

    model.eval()
    with torch.no_grad():
        valid_logits = model(_to_tensor(x_valid_processed))
        probabilities = torch.sigmoid(valid_logits).numpy().reshape(-1)

    predictions = (probabilities >= 0.5).astype(int)
    y_valid_np = y_valid.to_numpy().astype(int)
    metrics = {
        "model_version": MODEL_VERSION,
        "rows_used": int(len(data)),
        "feature_count_before_encoding": int(len(numeric_features) + len(categorical_features)),
        "feature_count_after_encoding": int(x_train_processed.shape[1]),
        "positive_rate": float(y.mean()),
        "precision": float(precision_score(y_valid_np, predictions, zero_division=0)),
        "recall": float(recall_score(y_valid_np, predictions, zero_division=0)),
        "f1_score": float(f1_score(y_valid_np, predictions, zero_division=0)),
        "roc_auc": float(roc_auc_score(y_valid_np, probabilities)),
        "pr_auc": float(average_precision_score(y_valid_np, probabilities)),
        "confusion_matrix": confusion_matrix(y_valid_np, predictions).tolist(),
    }

    MODEL_PATH.parent.mkdir(parents=True, exist_ok=True)
    torch.save(
        {
            "model_state_dict": model.state_dict(),
            "input_size": int(x_train_processed.shape[1]),
            "model_version": MODEL_VERSION,
        },
        MODEL_PATH,
    )
    joblib.dump(preprocessor, PREPROCESSOR_PATH)
    FEATURE_LIST_PATH.write_text(
        json.dumps(
            {
                "id_column": ID_COLUMN,
                "target_column": TARGET_COLUMN,
                "numeric_features": numeric_features,
                "categorical_features": categorical_features,
                "model_version": MODEL_VERSION,
            },
            indent=2,
        ),
        encoding="utf-8",
    )
    METRICS_PATH.write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    print(json.dumps(metrics, indent=2))
    return metrics


def load_ieee_test_data(
    test_transaction_path: Path = TEST_TRANSACTION_PATH,
    test_identity_path: Path = TEST_IDENTITY_PATH,
    sample_rows: Optional[int] = None,
) -> pd.DataFrame:
    """Load Kaggle test data for optional inference only; it has no isFraud label."""

    if not test_transaction_path.exists() or not test_identity_path.exists():
        missing = [
            str(path)
            for path in [test_transaction_path, test_identity_path]
            if not path.exists()
        ]
        raise FileNotFoundError(f"Missing IEEE-CIS test file(s): {', '.join(missing)}")

    transaction = pd.read_csv(test_transaction_path, nrows=sample_rows)
    identity = pd.read_csv(test_identity_path)
    return transaction.merge(identity, on=ID_COLUMN, how="left")


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Train FraudGuard AI on IEEE-CIS fraud data.")
    parser.add_argument("--epochs", type=int, default=8)
    parser.add_argument("--batch-size", type=int, default=1024)
    parser.add_argument("--learning-rate", type=float, default=0.001)
    parser.add_argument(
        "--sample-rows",
        type=int,
        default=None,
        help="Optional row limit for quick local smoke tests. Omit for full training.",
    )
    return parser.parse_args()


if __name__ == "__main__":
    args = parse_args()
    train_model(
        epochs=args.epochs,
        batch_size=args.batch_size,
        learning_rate=args.learning_rate,
        sample_rows=args.sample_rows,
    )
