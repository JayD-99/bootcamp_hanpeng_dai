"""Feature engineering helpers for daily market data."""

from __future__ import annotations

import numpy as np
import pandas as pd


REQUIRED_COLUMNS = {"date", "open", "high", "low", "close", "volume"}


def add_market_features(df: pd.DataFrame) -> pd.DataFrame:
    """Return a sorted copy with return, range, rolling, and weekday features.

    ``target_next_day_return`` is created for exploratory feature checks and is
    not used as an input feature. All engineered predictors use only current or
    earlier observations.
    """

    if not isinstance(df, pd.DataFrame):
        raise TypeError("df must be a pandas DataFrame.")
    missing = REQUIRED_COLUMNS - set(df.columns)
    if missing:
        raise ValueError(f"Missing required columns: {sorted(missing)}")

    featured = df.copy()
    featured["date"] = pd.to_datetime(featured["date"], errors="raise")
    featured = featured.sort_values("date").reset_index(drop=True)

    featured["daily_return"] = featured["close"].pct_change()
    safe_open = featured["open"].replace(0, np.nan)
    featured["intraday_range_pct"] = (featured["high"] - featured["low"]) / safe_open
    featured["volume_5d_mean"] = featured["volume"].rolling(window=5, min_periods=1).mean()
    featured["weekday"] = featured["date"].dt.day_name()

    weekday_dummies = pd.get_dummies(featured["weekday"], prefix="weekday", dtype=int)
    featured = pd.concat([featured, weekday_dummies], axis=1)
    featured["target_next_day_return"] = featured["daily_return"].shift(-1)
    return featured


def feature_target_correlations(
    df: pd.DataFrame, feature_columns: list[str], target: str = "target_next_day_return"
) -> pd.Series:
    """Return Pearson correlations between selected features and a target."""

    missing = [column for column in [*feature_columns, target] if column not in df.columns]
    if missing:
        raise ValueError(f"Columns not found: {missing}")
    return df[[*feature_columns, target]].corr(numeric_only=True)[target].drop(target)
