import json, uuid
from http.server import BaseHTTPRequestHandler, HTTPServer

QUOTAS = {"demo-key": 100}
USAGE = {}

class GatewayHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        key = self.headers.get("X-API-Key", "")
        if key not in QUOTAS:
            self.send_response(401)
            self.end_headers()
            self.wfile.write(b"unauthorized")
            return
        used = USAGE.get(key, 0)
        if used >= QUOTAS[key]:
            self.send_response(429)
            self.end_headers()
            self.wfile.write(b"quota exceeded")
            return
        USAGE[key] = used + 1
        payload = {"request_id": str(uuid.uuid4()), "status": "ok", "quota_used": USAGE[key], "quota_limit": QUOTAS[key]}
        body = json.dumps(payload).encode()
        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.end_headers()
        self.wfile.write(body)

if __name__ == "__main__":
    HTTPServer(("127.0.0.1", 8080), GatewayHandler).serve_forever()
