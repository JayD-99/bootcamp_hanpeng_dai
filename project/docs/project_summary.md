# AAPL Direction Research Project — Nontechnical Summary

## The problem

This project examined a tempting but difficult financial question: can recent AAPL market behavior help classify whether the next trading day's return will be positive? The intended reader is an analytics lead deciding whether the idea deserves additional time, data, and operational investment. The project was not designed to issue a trading signal. Its purpose was to build the complete lifecycle around the question and determine how much confidence the available evidence deserves.

The distinction matters. It is easy to fit a model and report one score. It is much harder to establish that the source data are reproducible, the features use only information available at prediction time, the test period truly follows the training period, the score is stable under alternate assumptions, and another person could operate the result safely. The project treats those lifecycle requirements as part of the answer.

## What was built

The repository contains a frozen 23-observation AAPL daily OHLCV snapshot acquired from Yahoo Finance. The snapshot is committed so the analysis can run even if a public endpoint is unavailable or later returns revised data. Source metadata and an optional refresh function document where the data came from. Reusable storage code handles CSV and Parquet, and cleaning code standardizes the schema, validates prices and volume, sorts timestamps, removes duplicate dates, and derives daily return, intraday range, and weekday.

Outlier analysis uses an IQR flag but does not automatically erase unusual market days. Instead, three scenarios are compared: all observed returns, exclusion of the largest absolute move, and 5th–95th percentile winsorization. EDA then summarizes missingness, center, spread, range, skew, correlation, the price path, the return distribution, and the relationship between return magnitude and volume.

Four model features are built with explicit timing controls: the previous return, the average and volatility of the previous three returns, and three-period momentum ending one day before the prediction row. The target is whether the next observed return is positive. Early missing rolling windows and the final unavailable target are left visible until a model-ready table is created.

The chosen modeling track is binary classification. A StandardScaler and logistic regression are contained in one sklearn Pipeline. The earliest 70% of model-ready rows train it; the latest 30% test it without shuffling. The saved artifact, metadata, test predictions, metrics, coefficient table, and model-variation table all come from the same cumulative notebook. A Flask API loads the saved model once and returns validated JSON predictions. A command-line step recreates clean and feature outputs with logging.

## What was found

Across the 23-day market window, AAPL's close ended about 3.0% lower. The path was not smooth. One day lost about 7.4% and had unusually high volume. Removing only the largest absolute return changes the period's compounded result from approximately -3.0% to +4.7%. This reversal is the clearest evidence that a headline based on the short sample is not stable.

The direction classifier correctly labeled four of six held-out days, or 66.7%. It correctly identified both down/flat observations and two of four up observations, producing precision of 100%, recall of 50%, and F1 of 66.7% for the up class. Those numbers can sound stronger than they are. Each test observation represents 16.7 percentage points of accuracy. A paired bootstrap based on the six test pairs gives a 95% interval from 33.3% to 100%, which covers poor, random-looking, and perfect outcomes.

Alternate decision thresholds also change the result: a lower threshold increases positive predictions, while a higher threshold can eliminate them. A volatility-regime split shows different accuracies, but each subgroup contains only three observations. These checks do not identify a winning threshold or regime. They demonstrate that the apparent result depends heavily on a few cases and assumptions.

## What should not be relied on

The model should not be used to place trades, automate approvals, or claim a profitable strategy. Accuracy is not profitability. The analysis includes no transaction costs, slippage, bid-ask spread, position sizing, or comparison with a properly defined buy-and-hold or naive directional benchmark over a long horizon. The 23-day window covers one ticker and one market episode. It omits news, macroeconomic conditions, options information, and broader market returns.

The bootstrap interval quantifies resampling uncertainty inside the tiny observed test set; it cannot manufacture market regimes that were never observed. Correct lagging protects against direct look-ahead but cannot make unstable relationships persistent. Logistic-regression coefficients are also not economic causes. With twelve training rows, their magnitudes and signs may move substantially when one row changes.

Operationally, the public source may be late or change schema, features may drift, model accuracy may decay, and an API may fail or slow down. The monitoring plan therefore names data freshness, null rate, PSI, rolling accuracy, latency, error rate, and business-delivery thresholds. It also names the model owner, platform on-call, and analytics lead rather than leaving responsibility implicit.

## Recommendation and next steps

The current result supports continued research only. The next phase should collect at least one to three years of consistent daily observations, add broader-market and event context, define naive and economic benchmarks before modeling, and run repeated walk-forward tests. Any paper strategy should include costs and an abstention rule. Thresholds and model configurations should be selected inside training/validation windows rather than by looking at the final test period.

The project is nevertheless useful: it proves that the entire path from raw data to a clean table, documented features, saved model, risk analysis, stakeholder report, API, monitoring plan, and orchestration plan can be reproduced. That foundation makes a larger validation phase easier and safer. The appropriate stakeholder decision is to retain the pipeline, reject present deployment, and invest next in evidence rather than complexity.

