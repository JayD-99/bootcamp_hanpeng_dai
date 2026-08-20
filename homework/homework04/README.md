# Stage 04: Data Acquisition and Ingestion

This submission implements two reproducible ingestion paths: a recent AAPL daily-price pull from Yahoo Finance's public chart endpoint and an HTML-table scrape of the Wikipedia S&P 500 constituents page. The executed notebook documents URLs, parameters, schemas, validation rules, assumptions, and saved filenames.

## Reproduce

1. Activate `bootcamp_env`.
2. Copy `.env.example` to `.env` if the local file is missing.
3. Run `notebooks/stage04_data-acquisition-and-ingestion_submission.ipynb` from the `homework04` folder.

No real API key is required. The local `.env` is excluded from Git.

## Outputs

- `data/raw/api_yahoo_AAPL_<timestamp>.csv`
- `data/raw/scrape_wikipedia_sp500_constituents_<timestamp>.csv`
