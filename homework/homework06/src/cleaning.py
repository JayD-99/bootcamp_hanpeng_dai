"""Modular cleaning functions used in the Stage 06 notebook."""

from __future__ import annotations

from collections.abc import Iterable

import pandas as pd


def _selected_numeric_columns(df: pd.DataFrame, columns: Iterable[str] | None) -> list[str]:
    """Validate and return numeric columns selected for transformation."""

    if columns is None:
        return list(df.select_dtypes(include="number").columns)
    selected = list(columns)
    missing = [column for column in selected if column not in df.columns]
    if missing:
        raise KeyError(f"Columns not found: {missing}")
    non_numeric = [column for column in selected if not pd.api.types.is_numeric_dtype(df[column])]
    if non_numeric:
        raise TypeError(f"Columns must be numeric: {non_numeric}")
    return selected


def fill_missing_median(
    df: pd.DataFrame, columns: Iterable[str] | None = None
) -> pd.DataFrame:
    """Return a copy with missing numeric values filled by column medians."""

    cleaned = df.copy()
    for column in _selected_numeric_columns(cleaned, columns):
        cleaned[column] = cleaned[column].fillna(cleaned[column].median())
    return cleaned


def drop_missing(
    df: pd.DataFrame, subset: Iterable[str] | None = None
) -> pd.DataFrame:
    """Return a copy with rows containing selected missing values removed."""

    subset_list = list(subset) if subset is not None else None
    return df.dropna(subset=subset_list).reset_index(drop=True)


def normalize_data(
    df: pd.DataFrame, columns: Iterable[str] | None = None
) -> pd.DataFrame:
    """Return a copy with selected numeric columns min-max scaled to [0, 1]."""

    normalized = df.copy()
    for column in _selected_numeric_columns(normalized, columns):
        minimum = normalized[column].min()
        maximum = normalized[column].max()
        span = maximum - minimum
        normalized[column] = 0.0 if span == 0 else (normalized[column] - minimum) / span
    return normalized
