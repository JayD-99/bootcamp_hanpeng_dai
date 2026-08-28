# Stakeholder Handoff Summary

## Overview

This project is an end-to-end research pipeline evaluating whether four lagged AAPL market features can classify the next trading day's direction. It includes frozen raw data, cleaning and feature code, a chronological logistic-regression baseline, uncertainty and scenario analysis, a written report, a saved model, an API, and operational plans.

## Findings and recommendation

The model scores 66.7% accuracy on only six held-out observations, with a 95% paired-bootstrap interval from 33.3% to 100%. The short period's cumulative return changes from -3.0% to +4.7% when its largest absolute move is excluded. These results are too sensitive for trading or production. Retain the system as a reproducible prototype and invest first in longer data collection and walk-forward validation.

## Assumptions, limitations, and risks

The 23-row snapshot may not represent future market regimes. Features omit news, broader market context, transaction costs, and slippage. Correct lagging avoids direct leakage but does not make the sample sufficient. Drift, source-schema changes, late data, API errors, and unclear ownership are addressed in `docs/monitoring_plan.md` and `docs/handoff_plan.md`.

## How to use the deliverables

Read `reports/stakeholder_report.md` for the decision summary. Run the cumulative notebook with the Flask API active to recreate every output. Technical users can call `POST /predict`, inspect `/metadata`, or recreate clean and feature tables with `python src/run_step.py --step features`.

## Suggested next steps

Collect one to three years of data, add benchmarks and costs, use repeated walk-forward validation, define an abstention policy, and promote a model only after the monitoring owners and rollback process are tested.

