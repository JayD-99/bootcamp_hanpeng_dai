# AAPL Next-Day Direction Prototype

**Prepared by:** Hanpeng Dai

**Decision audience:** risk-aware analytics lead

**Evidence window:** 2026-07-20 to 2026-08-19 (23 market observations)

## Executive summary

- AAPL's close changed **-3.0%** across this short window, including a **-7.4%** one-day decline. The sample does not support a stable trend claim.
- The chronological test accuracy is **66.7%** on only **6 test days**. Its 95% paired-bootstrap interval is **33.3% to 100.0%**, which is too wide for a production decision.
- Recommendation: retain the work as a monitored research prototype; gather a much longer history and use repeated walk-forward validation before any operational or trading use.

## Problem and method

The model asks whether four leakage-safe inputs - previous return, prior three-return mean, prior three-return volatility, and lagged three-period momentum - can classify the next observed return as positive. The earliest 70% of model-ready rows train a scaled logistic-regression pipeline; the latest 30% are held out without shuffling.

## Results

![Model evaluation](images/model_evaluation.png)

The confusion matrix and probabilities show which classes were missed rather than hiding errors inside one score. With so few test observations, one corrected prediction materially changes every metric.

![Evaluation risk](images/evaluation_risk.png)

Bootstrap, threshold, and volatility-regime panels show that performance depends on sample composition and decision assumptions. The best observed threshold scenario is **Threshold 0.50** with accuracy **66.7%**, but selecting it after seeing six test cases would be overfitting.

## Return sensitivity

Observed compounded return is **-3.0%**. Excluding the single largest absolute move changes it to **4.7%**. This reversal means the short-window headline is dominated by one day and must be communicated as scenario-dependent.

## Assumptions and risks

- The frozen 23-row snapshot is accurate and representative; neither assumption can be confirmed from this sample.
- Features avoid direct look-ahead but omit news, macro conditions, costs, slippage, and broader market context.
- AAPL and market behavior can drift, making training-period relationships obsolete.
- Bootstrap resampling describes uncertainty within the tiny test set; it does not create new market regimes.
- Accuracy is not profitability, and no backtest with transaction costs has been performed.

## Decision implications

Do not automate trades or stakeholder actions from the current model. Approve only a next research phase: collect one to three years of consistent data, define naive and market benchmarks, run repeated walk-forward tests, include transaction costs, and monitor data, model, system, and business metrics. Deployment should require stable out-of-time evidence rather than a single short test window.
