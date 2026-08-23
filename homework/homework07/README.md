# Stage 07: Outliers, Risk, and Assumptions

This submission generates a reproducible synthetic regression dataset with seeded randomness, implements reusable IQR and Z-score outlier detection plus winsorization, and compares summary statistics and linear-regression results across all, filtered, and winsorized treatments.

## Deliverables

- `homework07_outliers-risk-assumptions_submission.ipynb`
- `src/outliers.py`
- `data/raw/outlier_sensitivity_data.csv`
- `data/processed/outlier_treatment_comparison.csv`
- two figures in `reports/`

Run the notebook from the `homework07` directory. The setup cell recreates the raw CSV using random seed 42.
