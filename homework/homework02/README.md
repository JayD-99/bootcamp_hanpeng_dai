# Stage 02: Tooling Setup

This folder documents a reproducible Python project setup practised for FRE 5040. It contains a standard data-project scaffold, an environment-based configuration helper, an executed Jupyter environment check, and a frozen dependency list. The local `.env` uses only a dummy API key and is excluded from Git; `.env.example` documents the variables that another user must create.

## Structure

- `data/raw/`: unchanged source data
- `data/processed/`: transformed outputs
- `notebooks/`: executable analyses and checks
- `src/`: reusable Python code
- `docs/`: documentation
- `reports/`: generated reports or figures
- `model/`: model artifacts

## Reproduce the Check

1. Activate the course environment.
2. Copy `.env.example` to `.env` and use only a dummy key for this exercise.
3. Run `notebooks/00_project_setup.ipynb` from this homework folder.
