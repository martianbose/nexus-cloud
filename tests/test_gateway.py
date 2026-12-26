import unittest
from services.gateway.app import QUOTAS, USAGE

class TestGatewayConfig(unittest.TestCase):
    def test_demo_quota_exists(self):
        self.assertEqual(QUOTAS["demo-key"], 100)
        self.assertIsInstance(USAGE, dict)

if __name__ == "__main__":
    unittest.main()
