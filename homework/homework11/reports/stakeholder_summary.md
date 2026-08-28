### Decision summary

The baseline model's held-out RMSE is **24.5 target units**. Its 95% bootstrap interval is **7.4 to 36.3**, compared with **0.0 to 35.9** under the Gaussian approximation. The interval width shows that one point estimate understates the uncertainty.

**The result holds if** future observations resemble this sample, the predictor/target relationship remains approximately stable, and the extreme outcomes are not more frequent than they are here.

**Sensitivity:** Among the tested assumptions, **Baseline linear** has the lowest test RMSE (24.5). Differences across scenarios show how model form and outlier treatment affect conclusions; they should not be chosen after looking only for the best score. The highest subgroup RMSE is **North at 33.6** based on 15 held-out rows.

**Risk and recommendation:** Use this model only as a baseline range, not a precise promise. Report the bootstrap interval with the point estimate, monitor subgroup errors, and collect more observations before a high-impact decision. Refit and review the model if the data distribution, outlier rate, or segment mix changes materially.
