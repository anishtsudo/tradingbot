import unittest
from math import sqrt

from risk import daily_returns, max_drawdown, risk_metrics, sharpe_ratio, volatility


class TestRisk(unittest.TestCase):

    def test_max_drawdown(self):
        self.assertEqual(max_drawdown([]), 0)
        self.assertEqual(max_drawdown([100, 110, 120]), 0)
        # The worst fall is 120 to 90, even though the account recovers.
        self.assertAlmostEqual(max_drawdown([100, 120, 90, 130, 117]), 0.25)

    def test_daily_returns(self):
        self.assertEqual(daily_returns([105, 110, 100, 99], 100, minutes_per_day=2), [0.1, -0.1])

    def test_volatility_and_sharpe(self):
        returns = [0.01, 0.03]
        self.assertAlmostEqual(volatility(returns), sqrt(0.0002) * sqrt(252))
        self.assertAlmostEqual(sharpe_ratio(returns), 0.02 / sqrt(0.0002) * sqrt(252))

    def test_undefined_cases(self):
        self.assertIsNone(sharpe_ratio([0.01]))
        self.assertIsNone(volatility([]))
        self.assertIsNone(sharpe_ratio([0.0, 0.0, 0.0]))

    def test_risk_metrics(self):
        values = [1000.0] * 390 + [900.0] * 390
        result = risk_metrics(values, 1000.0)
        self.assertEqual(result["max_drawdown"], 0.1)
        self.assertLess(result["sharpe_ratio"], 0)

    def test_single_day(self):
        self.assertEqual(risk_metrics([1000.0] * 390, 1000.0),
                         {"max_drawdown": 0.0, "volatility": None, "sharpe_ratio": None})


if __name__ == '__main__':
    unittest.main()
