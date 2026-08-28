# Outlier Assumptions and Risk

Daily-return outliers are flagged with Tukey's 1.5×IQR rule. A flag is evidence that an observation is unusual relative to this short sample, not evidence that the market record is wrong. Valid extreme days remain in the baseline dataset because removing them would hide financial tail risk.

The pipeline compares three transparent scenarios: all observed returns, exclusion of the single largest absolute return, and winsorization at the 5th and 95th percentiles. If the headline cumulative return changes materially, the project reports that sensitivity instead of selecting whichever scenario looks best.

The main risk is that a 23-row window makes quartiles and tail estimates unstable. Outlier flags are therefore descriptive. Production decisions would require a much longer history and explicit market-regime analysis.

