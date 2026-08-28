"""Model visuals and stakeholder-ready Markdown reporting."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd
from sklearn.metrics import ConfusionMatrixDisplay


def save_model_figures(
    predictions: pd.DataFrame,
    scenario_table: pd.DataFrame,
    subgroup_table: pd.DataFrame,
    bootstrap_draws: np.ndarray,
    ci_low: float,
    ci_high: float,
    output_dir: Path,
) -> list[Path]:
    """Export model performance and risk figures with consistent labels."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    paths: list[Path] = []

    fig, axes = plt.subplots(1, 2, figsize=(12, 4.8))
    ConfusionMatrixDisplay.from_predictions(
        predictions["target_up"], predictions["predicted_up"],
        display_labels=["Down/flat", "Up"], cmap="Blues", colorbar=False, ax=axes[0],
    )
    axes[0].set_title("Chronological test confusion matrix")
    point_colors = np.where(predictions["target_up"] == 1, "#2a9d8f", "#d1495b")
    axes[1].scatter(predictions["date"], predictions["probability_up"], c=point_colors, s=80)
    axes[1].axhline(0.50, color="black", linestyle="--", linewidth=1, label="0.50 threshold")
    axes[1].set(title="Predicted probability on each test day", xlabel="Test date", ylabel="P(up next day)", ylim=(0, 1))
    axes[1].tick_params(axis="x", rotation=35)
    axes[1].legend()
    fig.tight_layout()
    path = output_dir / "model_evaluation.png"
    fig.savefig(path, dpi=170, bbox_inches="tight")
    plt.close(fig)
    paths.append(path)

    fig, axes = plt.subplots(1, 3, figsize=(15, 4.7))
    axes[0].hist(bootstrap_draws, bins=np.linspace(-0.05, 1.05, 12), color="#4c78a8", edgecolor="white")
    axes[0].axvline(ci_low, color="#e45756", linestyle="--", label="95% bootstrap CI")
    axes[0].axvline(ci_high, color="#e45756", linestyle="--")
    axes[0].set(title="Bootstrap accuracy uncertainty", xlabel="Accuracy", ylabel="Resamples", xlim=(-0.05, 1.05))
    axes[0].legend()

    bars = axes[1].bar(scenario_table["scenario"], scenario_table["accuracy"], color="#f2cf5b")
    axes[1].bar_label(bars, fmt="%.2f", padding=3)
    axes[1].set(title="Decision-threshold sensitivity", ylabel="Accuracy", ylim=(0, 1.05))
    axes[1].tick_params(axis="x", rotation=25)

    bars = axes[2].bar(subgroup_table["volatility_regime"], subgroup_table["accuracy"], color="#72b7b2")
    labels = [f"{value:.2f}\n(n={count})" for value, count in zip(subgroup_table["accuracy"], subgroup_table["test_rows"])]
    axes[2].bar_label(bars, labels=labels, padding=3)
    axes[2].set(title="Accuracy by volatility regime", ylabel="Accuracy", ylim=(0, 1.20))
    axes[2].tick_params(axis="x", rotation=20)

    fig.tight_layout()
    path = output_dir / "evaluation_risk.png"
    fig.savefig(path, dpi=170, bbox_inches="tight")
    plt.close(fig)
    paths.append(path)
    return paths


def write_stakeholder_report(
    clean_market: pd.DataFrame,
    metrics: pd.DataFrame,
    ci_summary: dict,
    threshold_scenarios: pd.DataFrame,
    return_sensitivity: pd.DataFrame,
    output_path: Path,
) -> str:
    """Write the project result as a stakeholder-ready Markdown report."""
    accuracy = float(metrics.loc[metrics["metric"] == "Accuracy", "value"].iloc[0])
    observed = return_sensitivity.loc[return_sensitivity["scenario"] == "Observed"].iloc[0]
    excluded = return_sensitivity.loc[return_sensitivity["scenario"] == "Exclude largest absolute move"].iloc[0]
    best_threshold = threshold_scenarios.loc[threshold_scenarios["accuracy"].idxmax()]
    start_close, end_close = clean_market["close"].iloc[[0, -1]]
    period_return = end_close / start_close - 1
    worst = clean_market.loc[clean_market["daily_return"].idxmin()]

    report = f"""# AAPL Next-Day Direction Prototype

**Prepared by:** Hanpeng Dai

**Decision audience:** risk-aware analytics lead

**Evidence window:** {clean_market['date'].min().date()} to {clean_market['date'].max().date()} ({len(clean_market)} market observations)

## Executive summary

- AAPL's close changed **{period_return:.1%}** across this short window, including a **{worst['daily_return']:.1%}** one-day decline. The sample does not support a stable trend claim.
- The chronological test accuracy is **{accuracy:.1%}** on only **{ci_summary['test_rows']} test days**. Its 95% paired-bootstrap interval is **{ci_summary['ci_low']:.1%} to {ci_summary['ci_high']:.1%}**, which is too wide for a production decision.
- Recommendation: retain the work as a monitored research prototype; gather a much longer history and use repeated walk-forward validation before any operational or trading use.

## Problem and method

The model asks whether four leakage-safe inputs - previous return, prior three-return mean, prior three-return volatility, and lagged three-period momentum - can classify the next observed return as positive. The earliest 70% of model-ready rows train a scaled logistic-regression pipeline; the latest 30% are held out without shuffling.

## Results

![Model evaluation](images/model_evaluation.png)

The confusion matrix and probabilities show which classes were missed rather than hiding errors inside one score. With so few test observations, one corrected prediction materially changes every metric.

![Evaluation risk](images/evaluation_risk.png)

Bootstrap, threshold, and volatility-regime panels show that performance depends on sample composition and decision assumptions. The best observed threshold scenario is **{best_threshold['scenario']}** with accuracy **{best_threshold['accuracy']:.1%}**, but selecting it after seeing six test cases would be overfitting.

## Return sensitivity

Observed compounded return is **{observed['cumulative_return_pct']:.1f}%**. Excluding the single largest absolute move changes it to **{excluded['cumulative_return_pct']:.1f}%**. This reversal means the short-window headline is dominated by one day and must be communicated as scenario-dependent.

## Assumptions and risks

- The frozen 23-row snapshot is accurate and representative; neither assumption can be confirmed from this sample.
- Features avoid direct look-ahead but omit news, macro conditions, costs, slippage, and broader market context.
- AAPL and market behavior can drift, making training-period relationships obsolete.
- Bootstrap resampling describes uncertainty within the tiny test set; it does not create new market regimes.
- Accuracy is not profitability, and no backtest with transaction costs has been performed.

## Decision implications

Do not automate trades or stakeholder actions from the current model. Approve only a next research phase: collect one to three years of consistent data, define naive and market benchmarks, run repeated walk-forward tests, include transaction costs, and monitor data, model, system, and business metrics. Deployment should require stable out-of-time evidence rather than a single short test window.
"""
    output_path = Path(output_path)
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(report, encoding="utf-8")
    return report
