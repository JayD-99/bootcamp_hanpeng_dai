# Modeling Assumptions and Interpretation

## Chosen track

The project uses a time-aware binary classification track. A scaled logistic-regression pipeline predicts whether the next daily return is positive. The earliest 70% of model-ready rows train the model; the latest 30% test it without shuffling.

## Main assumptions

- Lagged returns, rolling return moments, and momentum have a reasonably stable relationship with the next direction.
- The chronological test window is representative of future use.
- Observations are correctly ordered and engineered fields contain no target-day information.
- Logistic regression's linear log-odds form is a useful baseline.

## Coefficient interpretation

Because the inputs are standardized inside the pipeline, coefficient signs describe whether a one-standard-deviation increase in a feature raises or lowers estimated up-day log odds, holding the other features fixed. With 12 training rows, coefficients are unstable and must not be interpreted as durable economic effects.

## Trust level

The model is useful as a reproducible classroom baseline only. Six test observations, wide bootstrap uncertainty, threshold sensitivity, omitted variables, and possible market drift make the result unfit for trading or production use.

