"""Flask API for the Stage 13 regression model."""

from __future__ import annotations

import math
from pathlib import Path

import joblib
from flask import Flask, jsonify, request


BASE_DIR = Path(__file__).resolve().parent
MODEL_PATH = BASE_DIR / "model" / "model.pkl"

# Load once when the application starts, not once per request.
MODEL = joblib.load(MODEL_PATH)
EXPECTED_FEATURES = int(MODEL.n_features_in_)

app = Flask(__name__)


def predict_from_features(features):
    """Validate a two-value feature list and return one JSON-safe prediction."""
    if not isinstance(features, list):
        raise ValueError("features must be a JSON list")
    if len(features) != EXPECTED_FEATURES:
        raise ValueError(f"features must contain exactly {EXPECTED_FEATURES} values")

    try:
        numeric_features = [float(value) for value in features]
    except (TypeError, ValueError) as exc:
        raise ValueError("all features must be numeric") from exc

    if not all(math.isfinite(value) for value in numeric_features):
        raise ValueError("all features must be finite numbers")

    prediction = MODEL.predict([numeric_features])[0]
    return float(prediction)


@app.post("/predict")
def predict_json():
    """Predict from a JSON body such as {"features": [1, 2]}."""
    payload = request.get_json(silent=True)
    if not isinstance(payload, dict) or "features" not in payload:
        return jsonify(error="JSON body must include a features key"), 400

    try:
        prediction = predict_from_features(payload["features"])
    except ValueError as exc:
        return jsonify(error=str(exc)), 400
    return jsonify(prediction=prediction)


@app.get("/predict/<f1>/<f2>")
def predict_path(f1, f2):
    """Predict from two URL path values."""
    try:
        prediction = predict_from_features([f1, f2])
    except ValueError as exc:
        return jsonify(error=str(exc)), 400
    return jsonify(prediction=prediction)


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=False)
