"""Environment-driven project paths and stable configuration values."""

from __future__ import annotations

import os
from pathlib import Path


ROOT = Path(__file__).resolve().parents[1]


def _resolve_project_path(value: str | None, default: Path) -> Path:
    """Resolve an optional absolute or project-relative environment path."""
    if not value:
        return default
    candidate = Path(value).expanduser()
    return candidate if candidate.is_absolute() else ROOT / candidate


DATA_DIR = _resolve_project_path(os.getenv("PROJECT_DATA_DIR"), ROOT / "data")
RAW_DATA_DIR = DATA_DIR / "raw"
PROCESSED_DATA_DIR = DATA_DIR / "processed"
REPORTS_DIR = ROOT / "reports"
IMAGES_DIR = REPORTS_DIR / "images"
MODEL_DIR = ROOT / "model"
DOCS_DIR = ROOT / "docs"

TICKER = os.getenv("AAPL_SYMBOL", "AAPL")
MODEL_THRESHOLD = float(os.getenv("MODEL_THRESHOLD", "0.50"))
RAW_MARKET_PATH = RAW_DATA_DIR / "aapl_market_data.csv"


def ensure_directories() -> None:
    """Create every directory written by the pipeline."""
    for path in (RAW_DATA_DIR, PROCESSED_DATA_DIR, REPORTS_DIR, IMAGES_DIR, MODEL_DIR, DOCS_DIR):
        path.mkdir(parents=True, exist_ok=True)

