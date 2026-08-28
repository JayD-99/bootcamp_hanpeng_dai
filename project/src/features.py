"""Leakage-safe time-series feature engineering."""

from __future__ import annotations

import numpy as np
import pandas as pd


FEATURE_COLUMNS = ["return_lag1", "rolling_mean_3", "rolling_std_3", "momentum_3"]


def build_time_series_features(clean_market: pd.DataFrame) -> pd.DataFrame:
    """Create lagged features that use only information available before each row."""
    frame = clean_market.sort_values("date").reset_index(drop=True).copy()
    past_return = frame["daily_return"].shift(1)
    frame["return_lag1"] = past_return
    frame["rolling_mean_3"] = past_return.rolling(3).mean()
    frame["rolling_std_3"] = past_return.rolling(3).std()
    frame["momentum_3"] = frame["close"].shift(1).pct_change(3)

    frame["next_return"] = frame["daily_return"].shift(-1)
    frame["target_up"] = np.where(frame["next_return"].notna(), (frame["next_return"] > 0).astype(int), np.nan)
    return frame


def model_ready_frame(feature_frame: pd.DataFrame) -> pd.DataFrame:
    """Return rows complete for the fixed feature set and next-day target."""
    return feature_frame.dropna(subset=FEATURE_COLUMNS + ["target_up", "next_return"]).copy()


def feature_definitions() -> pd.DataFrame:
    """Return human-readable feature definitions and leakage controls."""
    return pd.DataFrame([
        {"feature": "return_lag1", "meaning": "previous trading day's close-to-close return", "leakage_control": "shifted by one day"},
        {"feature": "rolling_mean_3", "meaning": "mean of the prior three returns", "leakage_control": "rolling window applied after shift"},
        {"feature": "rolling_std_3", "meaning": "volatility of the prior three returns", "leakage_control": "rolling window applied after shift"},
        {"feature": "momentum_3", "meaning": "three-period close momentum ending one day earlier", "leakage_control": "close is shifted before pct_change"},
    ])

