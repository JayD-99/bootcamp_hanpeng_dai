# AAPL Market Data Quality and Trend Monitor

**Stage:** Problem Framing & Scoping (Stage 01)

## Problem Statement

Beginner retail investors can easily find AAPL price quotes, but they may not know whether the underlying data are complete, consistently typed, and suitable for analysis. A decision based on an incomplete date range, missing prices, or inconsistent formats can be misleading. This project will build a reproducible workflow that acquires recent AAPL daily market data, validates its structure and missingness, stores it in reusable formats, and produces descriptive summaries of price trends and volatility.

The project is intended to answer a data-readiness question before any investment analysis: is the collected dataset reliable enough to support a weekly review of AAPL's recent market behavior? Success means the workflow runs from top to bottom, preserves required fields, reports missing values and date coverage, and produces documented raw and processed files. The project is descriptive and educational; it does not recommend buying or selling a security.

## Stakeholder & User

The primary stakeholder and end user is a beginner retail investor who reviews AAPL once per week. The user needs a concise, reproducible summary before deciding whether to conduct deeper research. A course instructor or reviewer is a secondary user who needs to verify the workflow, assumptions, and outputs.

## Useful Answer & Decision

- **Framing:** Descriptive, not causal and not a price forecast.
- **Metrics:** Date coverage, row count, missing-value counts, closing-price change, daily-return volatility, and validation results.
- **Artifacts:** Executed notebooks, validated CSV/Parquet files, reusable Python utilities, and README documentation.
- **Decision supported:** Whether the dataset is sufficiently complete and well-formed for further analysis.

## Assumptions & Constraints

- Public data sources remain available and their page/API structures do not change unexpectedly.
- Recent daily data are sufficient for a workflow demonstration, but not for long-horizon investment conclusions.
- Market prices may include legitimate gaps on weekends and holidays.
- No paid service or real API secret is required.
- Results are educational and are not investment advice.

## Known Unknowns / Risks

- Public endpoints may be rate-limited or temporarily unavailable; requests will use timeouts and clear errors.
- Source column names or HTML structure may change; required-column validations will detect schema drift.
- Adjusted prices and corporate actions may affect comparisons; the source and fields will be documented.
- A small observation window may not represent other market regimes.

## Lifecycle Mapping

- Reliable source acquisition -> Data Acquisition & Ingestion (Stage 04) -> Validated raw API and scraped CSV files
- Reproducible storage -> Data Storage (Stage 05) -> CSV/Parquet files plus read/write utilities
- Consistent analytical input -> Data Preprocessing (Stage 06) -> Modular cleaning functions and a processed dataset
- Transparent communication -> All stages -> Executed notebooks, README sections, and stakeholder documentation

## Repo Plan

This homework folder uses `data/`, `src/`, `notebooks/`, and `docs/`. Later homework folders contain their own stage-specific artifacts so every submission can be reviewed independently. Changes will be committed at meaningful milestones after notebooks run successfully from top to bottom.
