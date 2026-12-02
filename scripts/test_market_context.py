from datetime import datetime, timedelta
import unittest
from math import erf, sqrt
from market_context import annotate_alert, atm_iv, constant_month, same_session_window


class MarketContextTest(unittest.TestCase):
    def test_forward_at_strike(self):
        days, sigma = 21, 0.3
        mid = 4 * erf(sigma * sqrt(days / 365) / (2 * sqrt(2)))
        self.assertAlmostEqual(atm_iv(4, mid, mid, days), sigma)

    def test_total_variance(self):
        self.assertAlmostEqual(constant_month(20, .2, 40, .4)**2, .12)

    def test_no_extrapolation(self):
        with self.assertRaises(ValueError):
            constant_month(10, .2, 25, .3)

    def test_same_event_in_three_backgrounds(self):
        prior = (.20, .30, .50, .10)
        for level in ("接近", "确认", "首次失效"):
            for current, label in [
                ((.21, .31, .48, .12), "市场转弱"),
                ((.19, .29, .53, .07), "市场改善"),
                ((None, .29, .53, .07), "检查不完整"),
            ]:
                key, actual, context = annotate_alert("same-event", level, prior, current)
                self.assertEqual((key, actual), ("same-event", level))
                self.assertIn(label, context)
                self.assertEqual("分歧" in context, label == "市场转弱" and level != "首次失效")

    def test_session_boundaries(self):
        def at(hour, minute):
            return datetime(2026, 12, 1, hour, minute)

        self.assertFalse(same_session_window(at(9, 20), at(9, 30)))
        self.assertTrue(same_session_window(at(9, 30), at(9, 40)))
        self.assertFalse(same_session_window(at(11, 30), at(13, 0)))
        self.assertTrue(same_session_window(at(13, 0), at(13, 10)))
        self.assertFalse(same_session_window(at(10, 0), at(10, 8)))
        self.assertFalse(same_session_window(at(10, 0), at(10, 10) + timedelta(days=1)))


if __name__ == "__main__":
    unittest.main()
