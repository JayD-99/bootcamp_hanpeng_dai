# Project Lifecycle Framework Guide

| Stage | Where the work lives | Project decision or contribution |
|---|---|---|
| 01 Problem framing | `README.md`, `docs/stakeholder_memo.md` | Support a research-funding decision, not a trade. |
| 02 Tooling setup | `.env.example`, `requirements.txt`, `src/config.py` | Use reproducible dependencies and environment-driven relative paths. |
| 03 Python fundamentals | `notebooks/python_fundamentals_summary.ipynb`, `src/utils.py`, `tests/` | Centralize column/date validation and confirm reusable imports. |
| 04 Acquisition | `src/ingestion.py`, `data/raw/` | Keep a frozen Yahoo snapshot; allow an explicit optional refresh. |
| 05 Storage | `src/storage.py`, CSV/Parquet files | Separate untouched raw data from reproducible processed outputs. |
| 06 Preprocessing | `src/cleaning.py`, `data/processed/aapl_clean.*` | Standardize, validate, sort, deduplicate, and preserve genuine missing first return. |
| 07 Outliers | `src/outliers.py`, `docs/outliers.md` | Flag unusual returns and report sensitivity rather than silently deleting risk. |
| 08 EDA | `src/eda.py`, `reports/images/eda_*.png` | Identify a short, tail-sensitive sample with no reliable volume-only relationship. |
| 09 Features | `src/features.py`, `docs/feature_definitions.md` | Build four shifted lag/rolling/momentum features without target-day information. |
| 10a Modeling choice | `docs/model_assumptions.md` | Choose the permitted classification track instead of regression. |
| 10b Time-series classification | `src/modeling.py`, `model/`, pipeline notebook | Use chronological validation and one preprocessing-to-model Pipeline. |
| 11 Evaluation and risk | `src/evaluation.py`, evaluation CSVs/figures | Pair metrics with bootstrap, threshold, and volatility-regime sensitivity. |
| 12 Delivery design | `reports/stakeholder_report.md` | Recommend more validation and reject current operational use. |
| 13 Productization | `app.py`, `docs/stakeholder_handoff_summary.md` | Serve the saved project model through validated JSON routes. |
| 14 Deployment and monitoring | `docs/monitoring_plan.md`, `docs/handoff_plan.md` | Define Data/Model/System/Business thresholds and owners. |
| 15 Orchestration | `docs/orchestration_plan.md`, `src/run_step.py` | Decompose the DAG and make clean/features callable with logging. |
| 16 Lifecycle review | this guide, `docs/project_summary.md`, `README.md` | Map every real artifact and make the repository runnable by a new reader. |

