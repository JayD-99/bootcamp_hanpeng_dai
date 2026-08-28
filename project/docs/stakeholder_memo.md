# Stakeholder Memo: AAPL Direction Research Prototype

## To

Analytics Lead responsible for deciding whether a short-horizon market model deserves further investment.

## Decision to support

Determine whether recent lagged returns, rolling volatility, momentum, and trading activity provide stable evidence about AAPL's next trading-day direction. The decision is whether to continue data collection and controlled validation, not whether to place a trade from the current sample.

## Scope

The project uses a frozen daily AAPL market snapshot and a chronological evaluation design. It will produce a reproducible pipeline, documented features, a classification baseline, uncertainty and sensitivity checks, stakeholder charts, a small prediction API, and operational monitoring and handoff plans.

## Constraints and assumptions

- The available sample is short and covers one ticker.
- Closing prices and volume do not include news, transaction costs, slippage, or investor constraints.
- All model features must be based only on information available before the predicted day.
- Performance must be evaluated out of time and communicated with the number of test observations.

## Success criteria

Success means a fully reproducible and reviewable lifecycle with honest risk communication. A model score alone is not success. Deployment would require a much longer history, repeated walk-forward validation, stable results across regimes, and defined operational owners.

