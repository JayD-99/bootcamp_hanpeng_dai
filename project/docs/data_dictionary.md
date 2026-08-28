# Data Dictionary and Source Notes

## Source

The project uses a frozen AAPL daily OHLCV snapshot originally acquired from Yahoo Finance's public chart endpoint. The snapshot is committed so the course submission runs without network access. `src/ingestion.py` contains an optional live refresh function and records the exact source URL and parameters.

## Raw fields

| Field | Type | Meaning |
|---|---|---|
| `date` | datetime | Market observation timestamp |
| `open` | float | Opening price in USD |
| `high` | float | Highest observed price in USD |
| `low` | float | Lowest observed price in USD |
| `close` | float | Closing price in USD |
| `volume` | integer | Shares traded |

## Preprocessed fields

| Field | Meaning |
|---|---|
| `daily_return` | Percentage change in close from the previous observation |
| `intraday_range_pct` | `(high - low) / open`, a scale-free daily range |
| `weekday` | Day name derived from the timestamp |

The first `daily_return` is intentionally missing because there is no prior row. It is removed only when a later analysis requires a complete return.

