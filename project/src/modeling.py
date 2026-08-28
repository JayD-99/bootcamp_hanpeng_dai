"""Time-aware classifier training, persistence, and prediction helpers."""

from __future__ import annotations

import json
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import accuracy_score, f1_score
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler

from src.features import FEATURE_COLUMNS, model_ready_frame


def chronological_split(feature_frame: pd.DataFrame, train_fraction: float = 0.70) -> tuple[pd.DataFrame, pd.DataFrame]:
    """Split model-ready rows chronologically without shuffling."""
    if not 0.5 <= train_fraction < 1:
        raise ValueError("train_fraction must be in [0.5, 1)")
    ready = model_ready_frame(feature_frame).sort_values("date").reset_index(drop=True)
    split_index = int(len(ready) * train_fraction)
    train, test = ready.iloc[:split_index].copy(), ready.iloc[split_index:].copy()
    if train.empty or test.empty:
        raise ValueError("chronological split produced an empty partition")
    if train["target_up"].nunique() < 2:
        raise ValueError("training period must contain both target classes")
    return train, test


def build_classifier(random_state: int = 42, regularization_c: float = 1.0) -> Pipeline:
    """Build the fixed preprocessing-to-logistic-regression pipeline."""
    return Pipeline([
        ("scale", StandardScaler()),
        ("logistic_regression", LogisticRegression(random_state=random_state, C=regularization_c)),
    ])


def fit_direction_classifier(
    feature_frame: pd.DataFrame,
    train_fraction: float = 0.70,
    random_state: int = 42,
) -> tuple[Pipeline, pd.DataFrame, pd.DataFrame, pd.DataFrame]:
    """Fit on the early period and return the model, splits, and test predictions."""
    train, test = chronological_split(feature_frame, train_fraction=train_fraction)
    model = build_classifier(random_state=random_state)
    model.fit(train[FEATURE_COLUMNS], train["target_up"].astype(int))

    predictions = test[["date", "daily_return", "next_return", "target_up", "rolling_std_3"]].copy()
    predictions["target_up"] = predictions["target_up"].astype(int)
    predictions["probability_up"] = model.predict_proba(test[FEATURE_COLUMNS])[:, 1]
    predictions["predicted_up"] = model.predict(test[FEATURE_COLUMNS]).astype(int)
    return model, train, test, predictions


def model_variation_table(
    feature_frame: pd.DataFrame,
    c_values=(0.10, 1.0, 10.0),
    train_fraction: float = 0.70,
    random_state: int = 42,
) -> pd.DataFrame:
    """Fit several documented regularization strengths on the same time split."""
    train, test = chronological_split(feature_frame, train_fraction=train_fraction)
    rows = []
    for c_value in c_values:
        candidate = build_classifier(random_state=random_state, regularization_c=float(c_value))
        candidate.fit(train[FEATURE_COLUMNS], train["target_up"].astype(int))
        prediction = candidate.predict(test[FEATURE_COLUMNS]).astype(int)
        rows.append({
            "regularization_C": float(c_value),
            "test_accuracy": float(accuracy_score(test["target_up"].astype(int), prediction)),
            "test_F1": float(f1_score(test["target_up"].astype(int), prediction, zero_division=0)),
        })
    return pd.DataFrame(rows)


def save_model_artifacts(model, metadata: dict, model_path: Path, metadata_path: Path) -> None:
    """Persist a fitted model and human-readable metadata."""
    model_path = Path(model_path)
    metadata_path = Path(metadata_path)
    model_path.parent.mkdir(parents=True, exist_ok=True)
    metadata_path.parent.mkdir(parents=True, exist_ok=True)
    joblib.dump(model, model_path)
    metadata_path.write_text(json.dumps(metadata, indent=2), encoding="utf-8")


def load_model(model_path: Path):
    """Load a saved joblib model."""
    return joblib.load(Path(model_path))


def predict_direction(model, features, threshold: float = 0.50) -> dict[str, float | int]:
    """Validate one feature vector and return class plus probability."""
    values = np.asarray(features, dtype=float)
    if values.shape != (len(FEATURE_COLUMNS),):
        raise ValueError(f"features must contain exactly {len(FEATURE_COLUMNS)} values")
    if not np.isfinite(values).all():
        raise ValueError("all features must be finite numbers")
    feature_frame = pd.DataFrame([values], columns=FEATURE_COLUMNS)
    probability = float(model.predict_proba(feature_frame)[0, 1])
    return {"prediction": int(probability >= threshold), "probability_up": probability}
