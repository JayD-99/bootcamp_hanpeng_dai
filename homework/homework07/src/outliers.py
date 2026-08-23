"""Reusable outlier detection and treatment functions."""

from __future__ import annotations

import pandas as pd


def _require_numeric(series: pd.Series) -> pd.Series:
    """Validate that ``series`` is numeric and return it unchanged."""

    if not isinstance(series, pd.Series):
        raise TypeError("Expected a pandas Series.")
    if not pd.api.types.is_numeric_dtype(series):
        raise TypeError(f"Series must be numeric; received {series.dtype}.")
    return series


def detect_outliers_iqr(series: pd.Series, k: float = 1.5) -> pd.Series:
    """Return a boolean mask for values outside ``k`` IQRs from Q1 and Q3.

    Missing values are not flagged. ``k=1.5`` is the conventional exploratory
    threshold, but the parameter should be chosen for the data context.
    """

    values = _require_numeric(series)
    if k <= 0:
        raise ValueError("k must be greater than zero.")
    q1 = values.quantile(0.25)
    q3 = values.quantile(0.75)
    iqr = q3 - q1
    lower_bound = q1 - k * iqr
    upper_bound = q3 + k * iqr
    return ((values < lower_bound) | (values > upper_bound)).fillna(False)


def detect_outliers_zscore(series: pd.Series, threshold: float = 3.0) -> pd.Series:
    """Return a boolean mask for absolute population Z-scores above a threshold.

    Missing values and a constant series are not flagged. Z-score thresholds
    are most interpretable when the distribution is approximately symmetric.
    """

    values = _require_numeric(series)
    if threshold <= 0:
        raise ValueError("threshold must be greater than zero.")
    standard_deviation = values.std(ddof=0)
    if pd.isna(standard_deviation) or standard_deviation == 0:
        return pd.Series(False, index=values.index, dtype=bool)
    zscores = (values - values.mean()) / standard_deviation
    return zscores.abs().gt(threshold).fillna(False)


def winsorize_series(
    series: pd.Series, lower: float = 0.05, upper: float = 0.95
) -> pd.Series:
    """Clip values to the selected lower and upper quantiles.

    The function preserves the original index and missing values. Quantile
    limits must satisfy ``0 <= lower < upper <= 1``.
    """

    values = _require_numeric(series)
    if not 0 <= lower < upper <= 1:
        raise ValueError("Quantile limits must satisfy 0 <= lower < upper <= 1.")
    lower_bound = values.quantile(lower)
    upper_bound = values.quantile(upper)
    return values.clip(lower=lower_bound, upper=upper_bound)
