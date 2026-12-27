import json
import threading
import unittest
from http.server import HTTPServer
from urllib.error import HTTPError
from urllib.request import Request, urlopen

from services.gateway import app as gateway_app


class TestGatewayHTTP(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.server = HTTPServer(("127.0.0.1", 0), gateway_app.GatewayHandler)
        cls.port = cls.server.server_address[1]
        cls.thread = threading.Thread(target=cls.server.serve_forever, daemon=True)
        cls.thread.start()

    @classmethod
    def tearDownClass(cls):
        cls.server.shutdown()
        cls.server.server_close()

    def setUp(self):
        gateway_app.QUOTAS.clear()
        gateway_app.QUOTAS["demo-key"] = 2
        gateway_app.USAGE.clear()

    def _get(self, api_key=None):
        headers = {"X-API-Key": api_key} if api_key is not None else {}
        req = Request(f"http://127.0.0.1:{self.port}/", headers=headers)
        try:
            with urlopen(req) as resp:
                return resp.status, resp.read().decode("utf-8")
        except HTTPError as err:
            return err.code, err.read().decode("utf-8")

    def test_200_valid_key_increments_quota(self):
        status, body = self._get("demo-key")
        self.assertEqual(status, 200)
        payload = json.loads(body)
        self.assertEqual(payload["status"], "ok")
        self.assertEqual(payload["quota_used"], 1)
        self.assertEqual(payload["quota_limit"], 2)

    def test_401_missing_or_invalid_key(self):
        status_missing, _ = self._get(None)
        status_invalid, _ = self._get("bad-key")
        self.assertEqual(status_missing, 401)
        self.assertEqual(status_invalid, 401)

    def test_429_quota_exceeded(self):
        s1, _ = self._get("demo-key")
        s2, _ = self._get("demo-key")
        s3, body = self._get("demo-key")
        self.assertEqual((s1, s2, s3), (200, 200, 429))
        self.assertIn("quota exceeded", body)


if __name__ == "__main__":
    unittest.main()
