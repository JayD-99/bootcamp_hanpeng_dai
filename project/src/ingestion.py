"""Market-data acquisition and validation functions."""

from __future__ import annotations

from datetime import date, timedelta
from pathlib import Path

import pandas as pd
import requests

from src.config import RAW_MARKET_PATH, TICKER
from src.utils import clean_column_names, require_columns


MARKET_COLUMNS = ["date", "open", "high", "low", "close", "volume"]


def validate_market_data(frame: pd.DataFrame) -> None:
    """Validate the minimum schema and domain rules for daily OHLCV data."""
    require_columns(frame, MARKET_COLUMNS)
    if frame.empty:
        raise ValueError("market dataset is empty")
    for column in ["open", "high", "low", "close"]:
        if pd.to_numeric(frame[column], errors="coerce").isna().any():
            raise ValueError(f"{column} contains missing or nonnumeric values")
        if (pd.to_numeric(frame[column], errors="coerce") <= 0).any():
            raise ValueError(f"{column} must be positive")
    volume = pd.to_numeric(frame["volume"], errors="coerce")
    if volume.isna().any() or (volume < 0).any():
        raise ValueError("volume must be numeric and nonnegative")


def load_raw_snapshot(path: Path = RAW_MARKET_PATH) -> pd.DataFrame:
    """Load and validate the committed raw snapshot."""
    frame = pd.read_csv(path)
    frame.columns = clean_column_names(frame.columns)
    validate_market_data(frame)
    return frame


def download_yahoo_daily(
    symbol: str = TICKER,
    start: str | date | None = None,
    end: str | date | None = None,
    timeout: int = 20,
) -> pd.DataFrame:
    """Download daily OHLCV observations from Yahoo's public chart endpoint."""
    end_date = pd.Timestamp(end or date.today()).tz_localize("UTC")
    start_date = pd.Timestamp(start or (date.today() - timedelta(days=90))).tz_localize("UTC")
    if start_date >= end_date:
        raise ValueError("start must be before end")

    url = f"https://query1.finance.yahoo.com/v8/finance/chart/{symbol}"
    params = {
        "period1": int(start_date.timestamp()),
        "period2": int((end_date + pd.Timedelta(days=1)).timestamp()),
        "interval": "1d",
        "events": "history",
    }
    response = requests.get(url, params=params, headers={"User-Agent": "FRE5040-course-project"}, timeout=timeout)
    response.raise_for_status()
    payload = response.json()["chart"]["result"][0]
    quote = payload["indicators"]["quote"][0]
    frame = pd.DataFrame(quote)
    frame.insert(0, "date", pd.to_datetime(payload["timestamp"], unit="s", utc=True).tz_convert(None))
    frame = frame[MARKET_COLUMNS].dropna().reset_index(drop=True)
    validate_market_data(frame)
    return frame


def acquire_market_data(refresh: bool = False, path: Path = RAW_MARKET_PATH) -> pd.DataFrame:
    """Return the frozen snapshot by default, or refresh and overwrite it on request."""
    if not refresh:
        return load_raw_snapshot(path)
    frame = download_yahoo_daily()
    path.parent.mkdir(parents=True, exist_ok=True)
    frame.to_csv(path, index=False)
    return frame

