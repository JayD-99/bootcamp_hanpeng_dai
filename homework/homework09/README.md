# Stage 09: Feature Engineering

This submission converts the Stage 08 AAPL EDA findings into reproducible features: daily return, intraday range percentage, a five-day rolling volume mean, and one-hot encoded weekday indicators. A next-day return column is used only as an exploratory target for correlation checks; this is not a trading model or investment advice.

## Deliverables

- `homework09_feature-engineering_submission.ipynb`
- `src/features.py`
- `data/raw/aapl_market_data.csv`
- `data/processed/aapl_features.csv`
- feature-check figures in `reports/`

Run the notebook from the `homework09` directory.
