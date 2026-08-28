"""Consistent CSV and Parquet persistence helpers."""

from __future__ import annotations

from pathlib import Path

import pandas as pd


def save_frame(frame: pd.DataFrame, path: Path) -> Path:
    """Save a table based on its .csv or .parquet suffix."""
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    suffix = path.suffix.lower()
    if suffix == ".csv":
        frame.to_csv(path, index=False)
    elif suffix in {".parquet", ".pq"}:
        frame.to_parquet(path, index=False)
    else:
        raise ValueError(f"unsupported table format: {suffix}")
    return path


def load_frame(path: Path, parse_dates: list[str] | None = None) -> pd.DataFrame:
    """Load a CSV or Parquet table based on its suffix."""
    path = Path(path)
    if not path.exists():
        raise FileNotFoundError(path)
    suffix = path.suffix.lower()
    if suffix == ".csv":
        return pd.read_csv(path, parse_dates=parse_dates)
    if suffix in {".parquet", ".pq"}:
        return pd.read_parquet(path)
    raise ValueError(f"unsupported table format: {suffix}")

