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

## Data acquisition and storage

The committed file `data/raw/aapl_market_data.csv` is a frozen Yahoo Finance daily OHLCV snapshot covering AAPL from 2026-07-20 through 2026-08-19. Keeping the snapshot makes every final-project run deterministic. `src/ingestion.py` can optionally refresh the file from the public chart endpoint, but the cumulative notebook uses the frozen snapshot by default.

Raw observations remain unchanged in `data/raw/`. Reproducible outputs are written to `data/processed/` as CSV for portability and Parquet for typed, compact reloads. Paths come from `src/config.py` and can be overridden with `PROJECT_DATA_DIR`; no code requires a user-specific absolute path.

## Analysis and feature assumptions

Outliers are flagged rather than automatically deleted. The project compares observed returns with largest-move exclusion and winsorization, then communicates how much the conclusion changes. Feature definitions and their leakage controls are documented in `docs/feature_definitions.md`; outlier treatment and risk are documented in `docs/outliers.md`.

## Modeling and delivery

The chosen track is time-aware binary classification. A `StandardScaler` and logistic regression are contained in one sklearn `Pipeline`; the earliest 70% of model-ready rows train it and the latest 30% test it without shuffling. `src/evaluation.py` adds bootstrap uncertainty, decision-threshold scenarios, and volatility-regime diagnostics. The stakeholder-ready result is `reports/stakeholder_report.md`.

## Key result and decision

The frozen dataset contains 23 daily observations and produces 18 model-ready rows: 12 for training and 6 for testing. The baseline reaches 66.7% test accuracy, but the 95% paired-bootstrap interval spans 33.3%–100%. The observed period return is about -3.0%, while excluding the largest absolute daily move changes it to about +4.7%.

The responsible decision is therefore **do not use this model for trading or production**. Preserve it as a reproducible research baseline, collect substantially more history, add transaction costs and benchmark rules, and use walk-forward validation before reconsidering deployment.

## Reproduce the full project from a fresh clone

The committed raw snapshot and saved model make the project deterministic. In Terminal 1:

```bash
git clone https://github.com/JayD-99/bootcamp_hanpeng_dai.git
cd bootcamp_hanpeng_dai/project
conda activate bootcamp_env
python -m pip install -r requirements.txt
python app.py
```

Leave the API running. In Terminal 2:

```bash
cd ~/Documents/bootcamp_hanpeng_dai/project
conda activate bootcamp_env
jupyter lab
```

Open `notebooks/project_pipeline.ipynb` and choose **Run → Run All Cells**. A successful run recreates the processed data, model, evaluation tables, images, stakeholder report, and orchestration log. The notebook also calls the running API and displays valid and invalid-request results. If the repository was cloned somewhere else, use that actual path instead of `~/Documents/...`.

## Command-line pipeline step

The reusable command below recreates the cleaned and feature datasets and records the run:

```bash
cd ~/Documents/bootcamp_hanpeng_dai/project
conda activate bootcamp_env
python src/run_step.py --step features
tail -n 5 reports/pipeline.log
```

It reads `data/raw/aapl_market_data.csv`, overwrites the same deterministic CSV and Parquet outputs, prints row counts, and logs success or failure. Running it twice is safe.

## Prediction API

Start the service from the `project/` directory with `python app.py`, then use one of these interfaces:

```bash
curl http://127.0.0.1:5000/health
curl http://127.0.0.1:5000/metadata
curl -X POST http://127.0.0.1:5000/predict \
  -H "Content-Type: application/json" \
  -d '{"features":[0.01,0.002,0.01,0.02]}'
curl http://127.0.0.1:5000/predict/0.01/0.002/0.01/0.02
```

Features must appear in this order: `return_lag1`, `rolling_mean_3`, `rolling_std_3`, `momentum_3`. A valid response contains `prediction` and `probability_up`. Missing, nonnumeric, nonfinite, or wrong-length inputs return HTTP 400 with an explanatory error. This endpoint exposes a research prototype, not financial advice.

## Main handoff artifacts

| Need | File |
|---|---|
| One cumulative, executed analysis | `notebooks/project_pipeline.ipynb` |
| Stakeholder decision report | `reports/stakeholder_report.md` |
| Saved model and contract | `model/model.pkl`, `model/model_metadata.json` |
| Monitoring and alert ownership | `docs/monitoring_plan.md` |
| Deployment checklist | `docs/handoff_plan.md` |
| Task dependencies and retry design | `docs/orchestration_plan.md` |
| Lifecycle-to-project mapping | `docs/lifecycle_framework_guide.md` |
| Nontechnical final narrative | `docs/project_summary.md` |
| Short handoff summary | `docs/stakeholder_handoff_summary.md` |

## Lifecycle map

| Stage | Project evidence |
|---|---|
| 01 | stakeholder question and decision-centered framing |
| 02 | repository structure, requirements, configuration, and secret handling |
| 03 | Python fundamentals notebook, reusable utilities, and tests |
| 04 | frozen raw snapshot, source metadata, validation, and ingestion code |
| 05 | CSV/Parquet storage and reload checks |
| 06 | cleaning rules, audit output, and processed tables |
| 07 | IQR flags, outlier policy, and return sensitivity scenarios |
| 08 | numeric EDA, correlations, exported charts, and findings |
| 09 | lagged features, definitions, missing-window handling, and leakage controls |
| 10 | chronological logistic-regression baseline and model variations |
| 11 | metrics, bootstrap interval, thresholds, subgroup checks, and risks |
| 12 | stakeholder-ready report and delivery visuals |
| 13 | persisted model, modular prediction code, Flask API, and API tests |
| 14 | monitoring thresholds, owners, responses, retraining, and handoff plan |
| 15 | orchestration design, dependencies, checkpoints, logging, and CLI proof |
| 16 | lifecycle guide, nontechnical synthesis, final audit, and README |

## Assumptions, risks, and next steps

- The 23-row snapshot is intentionally reproducible but far too short to represent market regimes.
- Lagging prevents direct look-ahead; it does not prove that the features contain a stable signal.
- The model omits news, market-wide context, transaction costs, slippage, and an abstention policy.
- Threshold and subgroup results use very few observations and must not be overinterpreted.
- A future iteration should collect one to three years of data, add naive and market benchmarks, evaluate repeated walk-forward windows, include costs, and promote a model only through the documented monitoring and approval process.
