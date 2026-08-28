# AAPL Direction Research Pipeline

## Project summary

This cumulative course project asks whether recent AAPL return behavior contains enough signal to classify the next trading day's direction. The workflow starts with a frozen daily market-data snapshot, then performs validation, cleaning, outlier review, exploratory analysis, leakage-safe feature engineering, chronological model evaluation, risk communication, and productization.

The project is a research prototype, not a trading recommendation. Its main value is demonstrating a reproducible end-to-end financial engineering lifecycle and showing why a technically correct model can still be too uncertain for deployment when the sample is small.

## Stakeholder context

The primary stakeholder is a risk-aware analytics lead deciding whether to fund a longer data-collection and validation phase. This person cares about reproducibility, out-of-time performance, sensitivity to extreme days, operational risks, and clear conditions under which the model should not be trusted.

## Goals, lifecycle, and deliverables

| Goal | Lifecycle work | Main deliverable |
|---|---|---|
| Build a reproducible market-data foundation | acquisition, storage, cleaning | `data/`, `src/ingestion.py`, `src/cleaning.py` |
| Test a next-day direction hypothesis | EDA, features, time-aware modeling | `notebooks/project_pipeline.ipynb`, `model/model.pkl` |
| Quantify uncertainty and sensitivity | bootstrap, scenario and subgroup checks | `src/evaluation.py`, `reports/` |
| Make the result reusable and governable | API, monitoring, orchestration, lifecycle review | `app.py`, `docs/`, `src/run_step.py` |

## Current structure

```text
project/
├── data/raw/            # frozen source snapshot
├── data/processed/      # reproducible pipeline outputs
├── notebooks/           # Python fundamentals and cumulative pipeline
├── src/                 # reusable project functions
├── docs/                # stakeholder and lifecycle documentation
├── reports/images/      # exported charts
├── model/               # saved model and metadata
├── tests/               # lightweight utility tests
├── app.py               # Flask prediction service
├── requirements.txt
└── README.md
```

## Early-stage setup

Create and activate the course environment, then install the project dependencies:

```bash
conda activate bootcamp_env
cd ~/Documents/bootcamp_hanpeng_dai/project
python -m pip install -r requirements.txt
```

Configuration is environment driven. Copy `.env.example` to `.env` only if local overrides are needed; `.env` is ignored and must never be committed.

