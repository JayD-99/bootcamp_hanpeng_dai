# AAPL Prototype: Evidence and Delivery Recommendation

**Prepared by:** Hanpeng Dai  
**Audience:** nontechnical project reviewer  
**Evidence window:** 2026-07-20 to 2026-08-19 (23 market observations)

## Executive summary

- AAPL's closing price changed **-3.0%** across this short window, but the path included a **-7.4%** one-day move. The sample is too short to treat the apparent direction as a stable trend.
- The Stage 10b classifier was correct on **4 of 6 test days (66.7%)**. Six observations are not enough to support trading or deployment.
- Recommendation: continue as a monitored research prototype, collect a much longer history, and use walk-forward evaluation before making an operational decision.

## What the data shows

![AAPL close and five-day average](images/price_trend.png)

**Interpretation:** The close and five-day average show a changing short-run path rather than a smooth, persistent trend. A moving average helps communication, but it does not turn this brief window into evidence of predictability.

![Return magnitude and volume](images/return_volume_relationship.png)

**Interpretation:** The most extreme return is visible, while volume alone does not organize all return magnitudes into a clear relationship. Important price moves may depend on news and other variables absent from this dataset.

![Sensitivity scenarios](images/sensitivity_scenarios.png)

**Interpretation:** The observed compounded return is **-3.0%** with daily volatility of **2.1%**. Excluding only the largest absolute move changes the compounded result to **4.7%**. The headline is therefore sensitive to how one extreme day is handled.

## Assumptions and risks

- The 23 rows are accurate, correctly ordered, and representative of normal market conditions.
- Closing prices and volume omit news, macroeconomic drivers, transaction costs, slippage, and investor constraints.
- The sample covers one ticker and only a few weeks; relationships may not generalize to another period or asset.
- Lag and rolling features avoid direct look-ahead, but a correct workflow cannot compensate for a very small test set.
- Historical association is not proof that a feature causes future return direction.

## Sensitivity summary

The observed, largest-move-excluded, and winsorized scenarios deliberately change the treatment of extreme returns. Because the cumulative result shifts when one observation changes, any stakeholder conclusion should be expressed as a range and paired with the scenario table in `sensitivity_summary.csv`.

## What this means for you

Do not use the current classifier to place trades or automate decisions. Approve the next phase only as data collection and validation work: gather at least one to three years of consistent observations, define a simple benchmark, run repeated walk-forward tests, include costs, and monitor performance by market regime. A deployment decision should require stable out-of-time results, not a single 6-day test score.
