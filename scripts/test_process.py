import unittest

from date_utils import parse_shiller_date
from process import _to_float, check_series


def _rows(*dates):
    return [{"Date": d} for d in dates]


class TestProcess(unittest.TestCase):
    def test_parse_shiller_date_handles_january_and_october(self):
        self.assertEqual(parse_shiller_date(2021.01), "2021-01-01")
        self.assertEqual(parse_shiller_date(2021.1), "2021-10-01")

    def test_missing_values_stay_blank(self):
        self.assertIsNone(_to_float(""))
        self.assertIsNone(_to_float("NA"))
        self.assertIsNone(_to_float(None))
        self.assertEqual(_to_float(68.71), 68.71)

    def test_unexpected_text_raises(self):
        with self.assertRaises(ValueError):
            _to_float("Sept price is Sept 1st close")

    def test_contiguous_series_passes(self):
        check_series(_rows("1871-01-01", "1871-02-01", "1871-03-01"))
        check_series(_rows("1871-01-01", "1871-02-01"), previous=(2, "1871-02-01"))

    def test_gap_fails(self):
        with self.assertRaises(SystemExit):
            check_series(_rows("1871-01-01", "1871-03-01"))

    def test_wrong_start_fails(self):
        with self.assertRaises(SystemExit):
            check_series(_rows("1871-02-01", "1871-03-01"))

    def test_shorter_than_previous_fails(self):
        with self.assertRaises(SystemExit):
            check_series(_rows("1871-01-01", "1871-02-01"), previous=(3, "1871-03-01"))


if __name__ == "__main__":
    unittest.main()
