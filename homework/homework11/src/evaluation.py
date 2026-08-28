"""Small, reusable evaluation and uncertainty helpers."""

from __future__ import annotations

import numpy as np
from scipy.stats import norm


def rmse(y_true, y_pred) -> float:
    """Return root mean squared error for equally sized arrays."""
    truth = np.asarray(y_true, dtype=float)
    prediction = np.asarray(y_pred, dtype=float)
    return float(np.sqrt(np.mean((truth - prediction) ** 2)))


def bootstrap_metric_ci(
    y_true,
    y_pred,
    metric_fn=rmse,
    n_boot: int = 1000,
    confidence: float = 0.95,
    random_state: int = 42,
):
    """Bootstrap paired predictions and return estimate, CI, and draws."""
    truth = np.asarray(y_true)
    prediction = np.asarray(y_pred)
    if truth.shape != prediction.shape:
        raise ValueError("y_true and y_pred must have the same shape")
    if n_boot < 500:
        raise ValueError("n_boot must be at least 500 for this assignment")

    rng = np.random.default_rng(random_state)
    draws = np.empty(n_boot, dtype=float)
    for index in range(n_boot):
        sample = rng.integers(0, len(truth), len(truth))
        draws[index] = metric_fn(truth[sample], prediction[sample])

    alpha = 1 - confidence
    low, high = np.quantile(draws, [alpha / 2, 1 - alpha / 2])
    return metric_fn(truth, prediction), float(low), float(high), draws


def gaussian_rmse_ci(y_true, y_pred, confidence: float = 0.95):
    """Normal-approximation CI for MSE, transformed back to RMSE units."""
    truth = np.asarray(y_true, dtype=float)
    prediction = np.asarray(y_pred, dtype=float)
    squared_error = (truth - prediction) ** 2
    mean_mse = squared_error.mean()
    standard_error = squared_error.std(ddof=1) / np.sqrt(len(squared_error))
    z_value = norm.ppf(0.5 + confidence / 2)
    low_mse = max(0.0, mean_mse - z_value * standard_error)
    high_mse = mean_mse + z_value * standard_error
    return float(np.sqrt(low_mse)), float(np.sqrt(high_mse))
