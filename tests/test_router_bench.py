import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "pipelines/evals"))

from router_bench import route_request


class TestRouterBench(unittest.TestCase):
    def test_tier_selection(self):
        tier_low, cost_low, _ = route_request(0.2, budget_ms=500.0)
        tier_high, cost_high, _ = route_request(0.9, budget_ms=500.0)
        self.assertEqual(tier_low, "fast-small")
        self.assertEqual(tier_high, "strong-fallback")
        self.assertLess(cost_low, cost_high)


if __name__ == "__main__":
    unittest.main()
