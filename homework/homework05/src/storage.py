"""Suffix-routed DataFrame storage utilities."""

from __future__ import annotations

from pathlib import Path
from typing import Any

import pandas as pd


def write_df(df: pd.DataFrame, path: str | Path, **kwargs: Any) -> Path:
    """Write ``df`` as CSV or Parquet based on the destination suffix."""

    destination = Path(path)
    destination.parent.mkdir(parents=True, exist_ok=True)
    suffix = destination.suffix.lower()

    if suffix == ".csv":
        options = {"index": False, **kwargs}
        df.to_csv(destination, **options)
    elif suffix == ".parquet":
        options = {"index": False, **kwargs}
        try:
            df.to_parquet(destination, **options)
        except ImportError as exc:
            raise RuntimeError(
                "Parquet support is missing. Install pyarrow or fastparquet."
            ) from exc
    else:
        raise ValueError(f"Unsupported file type: {suffix or '<none>'}")

    return destination


def read_df(path: str | Path, **kwargs: Any) -> pd.DataFrame:
    """Read a CSV or Parquet file based on its suffix."""

    source = Path(path)
    if not source.exists():
        raise FileNotFoundError(f"Data file does not exist: {source}")
    suffix = source.suffix.lower()

    if suffix == ".csv":
        return pd.read_csv(source, **kwargs)
    if suffix == ".parquet":
        try:
            return pd.read_parquet(source, **kwargs)
        except ImportError as exc:
            raise RuntimeError(
                "Parquet support is missing. Install pyarrow or fastparquet."
            ) from exc
    raise ValueError(f"Unsupported file type: {suffix or '<none>'}")
