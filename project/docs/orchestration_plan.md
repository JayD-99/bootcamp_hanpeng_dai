# Orchestration and System Design Plan

## Pipeline tasks and real interfaces

| ID | Task | Inputs | Outputs | Idempotent? |
|---|---|---|---|---|
| T1 | Acquire or load raw snapshot | Yahoo chart endpoint or `data/raw/aapl_market_data.csv` | validated raw DataFrame / raw CSV | Snapshot load: yes. Live refresh: no, because market state changes. |
| T2 | Clean and validate | `data/raw/aapl_market_data.csv` | `data/processed/aapl_clean.csv`, `.parquet` | Yes; deterministic rules overwrite the same paths. |
| T3 | Outlier and EDA analysis | cleaned table | summary CSVs and `reports/images/eda_*.png` | Yes; fixed functions and filenames. |
| T4 | Engineer features | cleaned table | `data/processed/aapl_features.csv`, `.parquet` | Yes; lag/rolling rules are deterministic. |
| T5 | Train and evaluate | feature table | `model/model.pkl`, metadata, predictions, metrics | Yes for the frozen data and seed; model artifact is overwritten deliberately. |
| T6 | Build stakeholder delivery | metrics, scenarios, figures | `reports/stakeholder_report.md` | Yes; generated from versioned inputs. |
| T7 | Serve predictions | saved model and metadata | Flask `/predict`, `/health`, `/metadata` responses | Long-running service; restart is safe, but not a batch-idempotent task. |

## Dependencies and parallel work

```text
T1 raw → T2 clean ─┬→ T3 outliers/EDA ─┐
                   └→ T4 features → T5 model/evaluation ─┬→ T6 report
                                                        └→ T7 API
```

T3 and T4 can run in parallel after T2. T6 waits for model metrics and the EDA/scenario figures. T7 waits for a valid saved model but does not need the final report.

## Logging, checkpoints, and retries

Every task logs start, success, row counts, paths, and exceptions. The CLI proof in `src/run_step.py` writes `reports/pipeline.log`. Durable checkpoints are the raw snapshot, cleaned table, feature table, model plus metadata, and final report. A downstream task checks that its expected input exists and has the required schema before running.

File-format or schema errors should not retry automatically because the same input will fail again; they open an issue for analyst review. A live API timeout may retry twice with exponential backoff (5 and 15 seconds), then preserve the previous raw snapshot. Model or report failures receive one clean rerun after inputs are verified. The service may restart once; repeated 5xx or load failures trigger rollback to the last known model artifact.

## Automation scope

Automate deterministic file steps now: load, clean, feature, model, metrics, and report generation. The current CLI automates the clean-and-feature boundary because it is common, testable, and safe to rerun. Keep live data refresh, model promotion, threshold changes, stakeholder approval, and rollback authorization manual. The dataset is too small and the model too uncertain to justify unattended retraining or deployment. Airflow and Prefect would add operational weight without solving the project's central evidence problem, so they are intentionally out of scope.

