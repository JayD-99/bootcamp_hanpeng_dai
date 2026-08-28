# Feature Definitions

The model predicts whether the **next** daily return is positive. All model inputs are shifted so they contain no information from the target day.

| Feature | Domain reasoning | Leakage control |
|---|---|---|
| `return_lag1` | recent direction may persist or reverse | previous return only |
| `rolling_mean_3` | summarizes short-run return level | prior three shifted returns |
| `rolling_std_3` | represents recent short-run volatility | prior three shifted returns |
| `momentum_3` | represents recent price direction over several observations | prices end one day before prediction row |

These features are hypotheses, not causal claims. Their usefulness must be judged with a chronological test split and compared with simple baselines.

