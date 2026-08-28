"""Small reusable data helpers used throughout the project."""

from __future__ import annotations

import re
from collections.abc import Iterable

import pandas as pd


def clean_column_names(columns: Iterable[object]) -> list[str]:
    """Convert labels to lowercase snake_case with repeated separators removed."""
    cleaned = []
    for column in columns:
        name = re.sub(r"[^0-9A-Za-z]+", "_", str(column).strip()).strip("_").lower()
        cleaned.append(re.sub(r"_+", "_", name))
    return cleaned


def parse_date_series(values: pd.Series) -> pd.Series:
    """Parse a pandas Series as datetimes and fail clearly on invalid values."""
    parsed = pd.to_datetime(values, errors="coerce")
    if parsed.isna().any():
        bad_count = int(parsed.isna().sum())
        raise ValueError(f"date column contains {bad_count} unparseable value(s)")
    return parsed


def require_columns(frame: pd.DataFrame, required: Iterable[str]) -> None:
    """Raise a useful error when required columns are absent."""
    missing = sorted(set(required) - set(frame.columns))
    if missing:
        raise ValueError(f"missing required columns: {missing}")

