import unittest
from decimal import Decimal
from entry_scenarios import compare
from hold_sell import InputError


class EntryTests(unittest.TestCase):
    def test_case(self):
        for price, expected in [("757.10", "32.1%"), ("747.30", "51.4%")]:
            result = compare("764.99", "781.71", price, "0", "0")
            self.assertEqual(format(result[2], ".1%"), expected)

    def test_costs(self):
        self.assertEqual(compare(10, 12, 9, 1, 1)[2], Decimal(2) / 3)
        self.assertEqual(compare(10, 12, 9, 2, 0)[2], 1)
        self.assertIsNone(compare(10, 12, 9, 3, 0)[2])

    def test_invalid(self):
        for price in [0, 10, 12, "NaN"]:
            with self.assertRaises((ValueError, InputError)):
                compare(10, 12, price, 0, 0)


if __name__ == "__main__":
    unittest.main()
