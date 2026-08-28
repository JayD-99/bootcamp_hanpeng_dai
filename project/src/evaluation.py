"""Classification metrics, uncertainty, scenarios, and subgroup diagnostics."""

from __future__ import annotations

import numpy as np
import pandas as pd
from sklearn.metrics import accuracy_score, f1_score, precision_score, recall_score


def classification_metric_table(y_true, y_pred) -> pd.DataFrame:
    """Return accuracy, precision, recall, and F1 in a tidy table."""
    return pd.DataFrame({
        "metric": ["Accuracy", "Precision", "Recall", "F1"],
        "value": [
            accuracy_score(y_true, y_pred),
            precision_score(y_true, y_pred, zero_division=0),
            recall_score(y_true, y_pred, zero_division=0),
            f1_score(y_true, y_pred, zero_division=0),
        ],
    })


def bootstrap_accuracy_ci(
    y_true,
    y_pred,
    n_boot: int = 1000,
    confidence: float = 0.95,
    random_state: int = 42,
) -> tuple[float, float, float, np.ndarray]:
    """Return observed accuracy, percentile CI, and paired bootstrap draws."""
    truth = np.asarray(y_true, dtype=int)
    prediction = np.asarray(y_pred, dtype=int)
    if truth.shape != prediction.shape or truth.size == 0:
        raise ValueError("truth and prediction must be nonempty and equally shaped")
    if n_boot < 500:
        raise ValueError("n_boot must be at least 500")
    rng = np.random.default_rng(random_state)
    draws = np.empty(n_boot)
    for index in range(n_boot):
        sample = rng.integers(0, len(truth), len(truth))
        draws[index] = accuracy_score(truth[sample], prediction[sample])
    alpha = 1 - confidence
    low, high = np.quantile(draws, [alpha / 2, 1 - alpha / 2])
    return float(accuracy_score(truth, prediction)), float(low), float(high), draws


def threshold_scenario_table(y_true, probability_up, thresholds=(0.35, 0.50, 0.65)) -> pd.DataFrame:
    """Compare classification outcomes under multiple decision thresholds."""
    truth = np.asarray(y_true, dtype=int)
    probability = np.asarray(probability_up, dtype=float)
    rows = []
    for threshold in thresholds:
        prediction = (probability >= threshold).astype(int)
        row = {"scenario": f"Threshold {threshold:.2f}", "threshold": float(threshold)}
        row.update({item.metric.lower(): float(item.value) for item in classification_metric_table(truth, prediction).itertuples()})
        rows.append(row)
    return pd.DataFrame(rows)


def volatility_subgroup_table(predictions: pd.DataFrame) -> pd.DataFrame:
    """Compare accuracy in lower- and higher-volatility test observations."""
    frame = predictions.copy()
    median_volatility = frame["rolling_std_3"].median()
    frame["volatility_regime"] = np.where(frame["rolling_std_3"] <= median_volatility, "Lower volatility", "Higher volatility")
    rows = []
    for regime, group in frame.groupby("volatility_regime"):
        rows.append({
            "volatility_regime": regime,
            "test_rows": int(len(group)),
            "accuracy": float(accuracy_score(group["target_up"], group["predicted_up"])),
        })
    return pd.DataFrame(rows).sort_values("volatility_regime").reset_index(drop=True)

