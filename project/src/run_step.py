"""CLI wrapper for the idempotent clean-and-feature pipeline task."""

from __future__ import annotations

import argparse
import json
import logging
import sys
from pathlib import Path

if __package__ in {None, ""}:
    sys.path.insert(0, str(Path(__file__).resolve().parents[1]))

from src.cleaning import clean_market_data
from src.config import PROCESSED_DATA_DIR, RAW_MARKET_PATH, REPORTS_DIR, ROOT
from src.features import build_time_series_features, model_ready_frame
from src.ingestion import load_raw_snapshot
from src.storage import save_frame


def _build_logger(log_path: Path) -> logging.Logger:
    log_path = Path(log_path)
    log_path.parent.mkdir(parents=True, exist_ok=True)
    logger = logging.getLogger("project.run_step")
    logger.setLevel(logging.INFO)
    logger.handlers.clear()
    handler = logging.FileHandler(log_path, encoding="utf-8")
    handler.setFormatter(logging.Formatter("%(asctime)s %(levelname)s %(message)s"))
    logger.addHandler(handler)
    return logger


def _portable_path(path: Path) -> str:
    """Prefer a project-relative path while still supporting external overrides."""
    path = Path(path)
    try:
        return str(path.resolve().relative_to(ROOT.resolve()))
    except ValueError:
        return str(path)


def run_feature_step(
    raw_path: Path = RAW_MARKET_PATH,
    processed_dir: Path = PROCESSED_DATA_DIR,
    log_path: Path = REPORTS_DIR / "pipeline.log",
) -> dict[str, object]:
    """Read raw data and deterministically recreate clean and feature outputs."""
    logger = _build_logger(log_path)
    processed_dir = Path(processed_dir)
    logger.info("feature step started raw_path=%s", _portable_path(raw_path))
    try:
        raw = load_raw_snapshot(Path(raw_path))
        clean = clean_market_data(raw)
        features = build_time_series_features(clean)
        outputs = {
            "clean_csv": processed_dir / "aapl_clean.csv",
            "clean_parquet": processed_dir / "aapl_clean.parquet",
            "features_csv": processed_dir / "aapl_features.csv",
            "features_parquet": processed_dir / "aapl_features.parquet",
        }
        save_frame(clean, outputs["clean_csv"])
        save_frame(clean, outputs["clean_parquet"])
        save_frame(features, outputs["features_csv"])
        save_frame(features, outputs["features_parquet"])
        result = {
            "status": "ok",
            "raw_rows": len(raw),
            "clean_rows": len(clean),
            "model_ready_rows": len(model_ready_frame(features)),
            "outputs": {name: _portable_path(path) for name, path in outputs.items()},
        }
        logger.info("feature step completed result=%s", result)
        return result
    except Exception:
        logger.exception("feature step failed")
        raise


def main() -> None:
    parser = argparse.ArgumentParser(description="Run one reusable project pipeline step")
    parser.add_argument("--step", choices=["features"], default="features")
    args = parser.parse_args()
    if args.step == "features":
        print(json.dumps(run_feature_step(), indent=2))


if __name__ == "__main__":
    main()
