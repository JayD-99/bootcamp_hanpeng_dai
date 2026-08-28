# Homework 11: Evaluation and Risk Communication

This folder contains Hanpeng Dai's Stage 11 submission. The executed notebook evaluates a common baseline across uncertainty, scenario, and subgroup checks.

- Submission notebook: `homework11_evaluation-risk-communication_submission.ipynb`
- Reusable evaluation functions: `src/evaluation.py`
- Input data: `data/raw/data_stage11_eval_risk.csv`
- Exported dashboard, tables, and stakeholder summary: `reports/`

The bootstrap uses 1,000 paired resamples with a fixed seed. All scenarios are evaluated on the same held-out observations for a fair comparison.
