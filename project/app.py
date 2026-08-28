"""Flask service for the saved AAPL direction classifier."""

from __future__ import annotations

import json
import math
from pathlib import Path

from flask import Flask, jsonify, request

from src.config import MODEL_DIR, MODEL_THRESHOLD
from src.features import FEATURE_COLUMNS
from src.modeling import load_model, predict_direction


MODEL_PATH = MODEL_DIR / "model.pkl"
METADATA_PATH = MODEL_DIR / "model_metadata.json"

# Load once when the service starts, not once per request.
MODEL = load_model(MODEL_PATH)
MODEL_METADATA = json.loads(METADATA_PATH.read_text(encoding="utf-8"))

app = Flask(__name__)


def _validated_features(values) -> list[float]:
    if not isinstance(values, list):
        raise ValueError("features must be a JSON list")
    if len(values) != len(FEATURE_COLUMNS):
        raise ValueError(f"features must contain exactly {len(FEATURE_COLUMNS)} values")
    try:
        numeric = [float(value) for value in values]
    except (TypeError, ValueError) as exc:
        raise ValueError("all features must be numeric") from exc
    if not all(math.isfinite(value) for value in numeric):
        raise ValueError("all features must be finite numbers")
    return numeric


def _prediction_response(values):
    features = _validated_features(values)
    result = predict_direction(MODEL, features, threshold=MODEL_THRESHOLD)
    result["feature_names"] = FEATURE_COLUMNS
    return result


@app.get("/health")
def health():
    return jsonify(status="ok", model_version=MODEL_METADATA["model_version"])


@app.get("/metadata")
def metadata():
    return jsonify(MODEL_METADATA)


@app.post("/predict")
def predict_json():
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict) or "features" not in payload:
        return jsonify(error="JSON body must include a features key"), 400
    try:
        return jsonify(_prediction_response(payload["features"]))
    except ValueError as exc:
        return jsonify(error=str(exc)), 400


@app.get("/predict/<f1>/<f2>/<f3>/<f4>")
def predict_path(f1, f2, f3, f4):
    try:
        return jsonify(_prediction_response([f1, f2, f3, f4]))
    except ValueError as exc:
        return jsonify(error=str(exc)), 400


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)

