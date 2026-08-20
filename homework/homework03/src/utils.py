"""Utility functions for the Stage 03 dataset."""

from __future__ import annotations

import pandas as pd


def get_summary_stats(df: pd.DataFrame) -> pd.DataFrame:
    """Return descriptive statistics for all numeric columns in ``df``.

    Raises
    ------
    ValueError
        If the input contains no numeric columns.
    """

    numeric = df.select_dtypes(include="number")
    if numeric.empty:
        raise ValueError("The DataFrame has no numeric columns to summarize.")
    return numeric.describe().T
