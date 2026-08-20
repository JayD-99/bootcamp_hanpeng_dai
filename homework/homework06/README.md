# Stage 06: Data Preprocessing

This submission applies modular cleaning functions to the provided `starter_data.csv` and saves a reproducible processed dataset.

## Cleaning Strategy

1. Parse `date` as a datetime and inspect shape, data types, duplicates, and missing-value counts before transformation.
2. Use `fill_missing_median()` on numeric columns. Median filling is robust to extreme values, but it can reduce natural variation. The provided dataset has no missing values, so this step leaves its values unchanged while demonstrating reusable behavior.
3. Use `drop_missing()` only after filling numeric values. Dropping rows can reduce sample size and introduce bias; in this dataset it removes no rows.
4. Use `normalize_data()` to min-max scale numeric columns to `[0, 1]`. This makes numeric ranges comparable but removes original units. Constant columns are mapped to `0.0` to avoid division by zero.
5. Save the final result to `data/processed/cleaned_starter_data.csv` and compare its shape, missingness, and numeric range with the raw data.

The raw file is never overwritten.
