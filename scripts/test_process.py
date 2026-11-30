import unittest

from date_utils import parse_shiller_date
from process import _to_float


class TestProcess(unittest.TestCase):
    def test_parse_shiller_date_handles_january_and_october(self):
        self.assertEqual(parse_shiller_date(2021.01), "2021-01-01")
        self.assertEqual(parse_shiller_date(2021.1), "2021-10-01")

    def test_missing_values_stay_blank(self):
        self.assertIsNone(_to_float(""))
        self.assertIsNone(_to_float("NA"))
        self.assertIsNone(_to_float(None))
        self.assertEqual(_to_float(68.71), 68.71)


if __name__ == "__main__":
    unittest.main()
