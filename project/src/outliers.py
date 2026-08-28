"""Outlier flags and sensitivity scenarios for project returns."""

from __future__ import annotations

import numpy as np
import pandas as pd


def iqr_bounds(series: pd.Series, multiplier: float = 1.5) -> tuple[float, float]:
    """Return lower and upper Tukey IQR bounds for nonmissing values."""
    values = pd.to_numeric(series, errors="coerce").dropna()
    if values.empty:
        raise ValueError("cannot calculate IQR bounds for an empty series")
    q1, q3 = values.quantile([0.25, 0.75])
    spread = q3 - q1
    return float(q1 - multiplier * spread), float(q3 + multiplier * spread)


def flag_iqr_outliers(frame: pd.DataFrame, column: str, multiplier: float = 1.5) -> pd.DataFrame:
    """Return a copy with a documented boolean IQR flag."""
    result = frame.copy()
    lower, upper = iqr_bounds(result[column], multiplier=multiplier)
    result[f"{column}_outlier"] = ~result[column].between(lower, upper) & result[column].notna()
    return result


def _return_summary(name: str, series: pd.Series) -> dict[str, float | int | str]:
    values = pd.to_numeric(series, errors="coerce").dropna()
    return {
        "scenario": name,
        "observations": int(len(values)),
        "cumulative_return_pct": float((np.prod(1 + values) - 1) * 100),
        "mean_daily_return_pct": float(values.mean() * 100),
        "daily_volatility_pct": float(values.std(ddof=1) * 100),
    }


def return_sensitivity_table(series: pd.Series) -> pd.DataFrame:
    """Compare observed returns with two transparent outlier treatments."""
    values = pd.to_numeric(series, errors="coerce").dropna()
    if len(values) < 5:
        raise ValueError("at least five returns are required for sensitivity analysis")
    largest_label = values.abs().idxmax()
    without_largest = values.drop(index=largest_label)
    winsorized = values.clip(values.quantile(0.05), values.quantile(0.95))
    return pd.DataFrame([
        _return_summary("Observed", values),
        _return_summary("Exclude largest absolute move", without_largest),
        _return_summary("Winsorize 5th–95th percentiles", winsorized),
    ])

