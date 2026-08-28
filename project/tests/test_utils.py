import unittest

import pandas as pd

from src.utils import clean_column_names, parse_date_series, require_columns


class UtilsTests(unittest.TestCase):
    def test_clean_column_names(self):
        self.assertEqual(clean_column_names([" Daily Return ", "Trade-Volume"]), ["daily_return", "trade_volume"])

    def test_parse_date_series(self):
        result = parse_date_series(pd.Series(["2026-08-01", "2026-08-02"]))
        self.assertTrue(pd.api.types.is_datetime64_any_dtype(result))

    def test_require_columns(self):
        with self.assertRaises(ValueError):
            require_columns(pd.DataFrame({"a": [1]}), ["a", "b"])


if __name__ == "__main__":
    unittest.main()

