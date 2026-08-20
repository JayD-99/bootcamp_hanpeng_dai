# Stage 05: Data Storage

This submission implements a reproducible storage layer for a market DataFrame. The executed notebook reads the most recent Stage 04 AAPL API file, writes CSV and Parquet copies through reusable utilities, reloads both formats, and validates shapes and critical data types.

## Data Storage

- `data/raw/` stores the CSV representation. CSV is portable, human-readable, and easy to inspect, but it does not preserve every data type automatically.
- `data/processed/` stores the Parquet representation. Parquet is compact, column-oriented, and preserves typed columns such as datetimes more reliably.
- `.env` defines `DATA_DIR_RAW=data/raw` and `DATA_DIR_PROCESSED=data/processed`; it is local and excluded from Git.
- `src/storage.py` provides `write_df()` and `read_df()`. Each function routes by `.csv` or `.parquet` suffix, creates missing output directories when appropriate, and raises a clear message when Parquet support is unavailable.

Run `homework05_data-storage_submission.ipynb` from this folder after Stage 04 has produced its API CSV.
