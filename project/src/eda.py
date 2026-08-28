"""EDA summaries and reproducible project visualizations."""

from __future__ import annotations

from pathlib import Path

import matplotlib.pyplot as plt
import numpy as np
import pandas as pd


def eda_summary(frame: pd.DataFrame) -> pd.DataFrame:
    """Return count, missingness, center, spread, range, and skew for numeric columns."""
    numeric = frame.select_dtypes(include="number")
    return pd.DataFrame({
        "count": numeric.count(),
        "missing": numeric.isna().sum(),
        "mean": numeric.mean(),
        "median": numeric.median(),
        "std": numeric.std(),
        "min": numeric.min(),
        "max": numeric.max(),
        "skew": numeric.skew(),
    })


def correlation_matrix(frame: pd.DataFrame) -> pd.DataFrame:
    """Return Pearson correlations for numeric project columns."""
    return frame.select_dtypes(include="number").corr()


def save_eda_figures(frame: pd.DataFrame, output_dir: Path) -> list[Path]:
    """Create three labeled EDA figures and return their paths."""
    output_dir = Path(output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)
    market = frame.sort_values("date").copy()
    market["close_5d_mean"] = market["close"].rolling(5, min_periods=1).mean()
    market["volume_millions"] = market["volume"] / 1_000_000
    colors = {"blue": "#2f6690", "orange": "#f28e2b", "green": "#2a9d8f", "red": "#d1495b"}
    paths: list[Path] = []

    fig, ax = plt.subplots(figsize=(10, 5.3))
    ax.plot(market["date"], market["close"], marker="o", linewidth=2, color=colors["blue"], label="Daily close")
    ax.plot(market["date"], market["close_5d_mean"], linewidth=2.5, color=colors["orange"], label="5-day average")
    ax.set(title="AAPL close and short moving average", xlabel="Date", ylabel="Closing price (USD)")
    ax.tick_params(axis="x", rotation=35)
    ax.legend()
    fig.tight_layout()
    path = output_dir / "eda_price_trend.png"
    fig.savefig(path, dpi=170, bbox_inches="tight")
    plt.close(fig)
    paths.append(path)

    returns = market["daily_return"].dropna() * 100
    fig, axes = plt.subplots(1, 2, figsize=(11, 4.6))
    axes[0].hist(returns, bins=10, color=colors["blue"], edgecolor="white")
    axes[0].axvline(returns.mean(), color=colors["red"], linestyle="--", label="Mean")
    axes[0].set(title="Daily return distribution", xlabel="Daily return (%)", ylabel="Count")
    axes[0].legend()
    axes[1].boxplot(returns, vert=True, patch_artist=True, boxprops={"facecolor": colors["orange"]})
    axes[1].set(title="Daily return outlier view", ylabel="Daily return (%)", xticks=[1], xticklabels=["AAPL"])
    fig.tight_layout()
    path = output_dir / "eda_return_distribution.png"
    fig.savefig(path, dpi=170, bbox_inches="tight")
    plt.close(fig)
    paths.append(path)

    valid = market.dropna(subset=["daily_return"]).copy()
    point_colors = np.where(valid["daily_return"] >= 0, colors["green"], colors["red"])
    fig, ax = plt.subplots(figsize=(9, 5.2))
    ax.scatter(valid["volume_millions"], valid["daily_return"].abs() * 100, c=point_colors, s=75, alpha=0.85, edgecolor="white")
    ax.set(title="Return magnitude and trading volume", xlabel="Volume (millions)", ylabel="Absolute daily return (%)")
    fig.tight_layout()
    path = output_dir / "eda_return_volume.png"
    fig.savefig(path, dpi=170, bbox_inches="tight")
    plt.close(fig)
    paths.append(path)
    return paths

