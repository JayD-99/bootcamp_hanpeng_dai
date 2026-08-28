# Homework 13: Productization

This small Flask service exposes a two-feature linear-regression model through two routes. The model was trained on the assignment's reproducible `make_regression` dataset and saved with `joblib`. `app.py` loads `model/model.pkl` once at startup and reuses it for every request.

## Start the server

From `homework/homework13/` with `bootcamp_env` active:

```bash
python app.py
```

The server runs at `http://127.0.0.1:5000`. Leave that terminal open while making requests.

## POST example

```bash
curl -X POST http://127.0.0.1:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"features": [1.5, -0.5]}'
```

Example response:

```json
{"prediction": 94.54347311697772}
```

## GET example

```bash
curl http://127.0.0.1:5000/predict/1.5/-0.5
```

Example response:

```json
{"prediction": 94.54347311697772}
```

## Bad input

A missing `features` key, the wrong number of feature values, a nonnumeric value, or a non-finite value returns JSON and HTTP 400 instead of a traceback.

```bash
curl -i -X POST http://127.0.0.1:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"features": [1.5]}'
```

```json
{"error":"features must contain exactly 2 values"}
```

The submission notebook trains and reloads the model, then uses `requests.post` and `requests.get` to test both valid routes and bad inputs while the server is running.
