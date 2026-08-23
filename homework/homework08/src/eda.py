"""Reusable exploratory data analysis summaries."""

from __future__ import annotations

from typing import Any

import pandas as pd


def eda_summary(df: pd.DataFrame) -> dict[str, Any]:
    """Return numeric, categorical, missingness, and attention summaries.

    The input DataFrame is not modified. Attention flags identify columns with
    at least 20% missingness, no more than one observed value, or a single value
    accounting for at least 90% of observed rows.
    """

    if not isinstance(df, pd.DataFrame):
        raise TypeError("df must be a pandas DataFrame.")
    if df.empty:
        raise ValueError("df must contain at least one row.")

    numeric_columns = list(df.select_dtypes(include="number").columns)
    non_numeric_columns = [column for column in df.columns if column not in numeric_columns]

    missing = pd.DataFrame(
        {
            "missing_count": df.isna().sum(),
            "missing_pct": df.isna().mean(),
        }
    )

    if numeric_columns:
        numeric = df[numeric_columns].describe().T
        numeric["skew"] = df[numeric_columns].skew()
        numeric["kurtosis"] = df[numeric_columns].kurtosis()
    else:
        numeric = pd.DataFrame()

    categorical_profiles: dict[str, pd.DataFrame] = {}
    for column in non_numeric_columns:
        counts = df[column].value_counts(dropna=False)
        categorical_profiles[column] = pd.DataFrame(
            {"count": counts, "proportion": counts / len(df)}
        )

    attention_rows = []
    for column in df.columns:
        observed = df[column].dropna()
        dominant_share = observed.value_counts(normalize=True).iloc[0] if not observed.empty else 0.0
        attention_rows.append(
            {
                "column": column,
                "high_missingness": bool(missing.loc[column, "missing_pct"] >= 0.20),
                "near_zero_variance": bool(observed.nunique() <= 1),
                "dominant_value_share": float(dominant_share),
                "dominant_category": bool(dominant_share >= 0.90),
            }
        )
    attention = pd.DataFrame(attention_rows).set_index("column")

    return {
        "shape": df.shape,
        "dtypes": df.dtypes.astype(str).rename("dtype").to_frame(),
        "missing": missing,
        "numeric": numeric,
        "categorical": categorical_profiles,
        "attention": attention,
    }
