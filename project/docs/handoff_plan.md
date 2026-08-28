# Deployment Handoff Plan

- Clone the repository, create Python 3.10 environment, and install `project/requirements.txt`.
- Run `python src/run_step.py --step features`; inspect `reports/pipeline.log` and processed row counts.
- Start `python app.py`, then confirm `GET /health` reports `status: ok` and the expected model version.
- Use `GET /metadata` to verify feature order, training window, threshold, and model metrics before sending predictions.
- Follow `docs/monitoring_plan.md` for data, model, system, and business alert thresholds.
- On an alert, open a GitHub Issue, attach the model version and relevant log excerpt, and suspend forecasts if schema or drift is unresolved.
- Platform on-call may restart or roll back the service; the model owner investigates performance; the analytics lead approves promotion or rollback.
- Recreate stakeholder outputs by running `notebooks/project_pipeline.ipynb` from top to bottom with the API running.

