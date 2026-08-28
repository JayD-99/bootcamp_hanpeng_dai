"""Reusable validation and preprocessing for the AAPL market snapshot."""

from __future__ import annotations

import pandas as pd

from src.ingestion import MARKET_COLUMNS, validate_market_data
from src.utils import clean_column_names, parse_date_series, require_columns


NUMERIC_MARKET_COLUMNS = ["open", "high", "low", "close", "volume"]


def cleaning_audit(frame: pd.DataFrame) -> pd.Series:
    """Return a compact audit of issues present before cleaning."""
    return pd.Series({
        "input_rows": len(frame),
        "duplicate_rows": int(frame.duplicated().sum()),
        "missing_cells": int(frame.isna().sum().sum()),
        "missing_dates": int(pd.to_datetime(frame.get("date"), errors="coerce").isna().sum()),
    }, name="count")


def clean_market_data(frame: pd.DataFrame) -> pd.DataFrame:
    """Standardize, validate, deduplicate, sort, and add reproducible return fields."""
    clean = frame.copy()
    clean.columns = clean_column_names(clean.columns)
    require_columns(clean, MARKET_COLUMNS)
    clean["date"] = parse_date_series(clean["date"])
    for column in NUMERIC_MARKET_COLUMNS:
        clean[column] = pd.to_numeric(clean[column], errors="coerce")
    clean = clean.drop_duplicates(subset=["date"], keep="last").sort_values("date").reset_index(drop=True)
    validate_market_data(clean)

    clean["daily_return"] = clean["close"].pct_change()
    clean["intraday_range_pct"] = (clean["high"] - clean["low"]) / clean["open"]
    clean["weekday"] = clean["date"].dt.day_name()
    return clean

