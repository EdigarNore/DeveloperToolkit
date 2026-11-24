
from http.server import BaseHTTPRequestHandler, HTTPServer
import secrets
import os
import json


# Demo token loaded from an environment variable.
ACCESS_TOKEN = os.getenv("ACCESS_TOKEN")


class BearerAuthServer(BaseHTTPRequestHandler):

    def send_json(self, status, data):
        body = json.dumps(data).encode("utf-8")

        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()

        self.wfile.write(body)

    def do_GET(self):

        if not ACCESS_TOKEN:
            self.send_json(500, {
                "error": "Server authentication is not configured"
            })
            return

        authorization = self.headers.get("Authorization", "")
        parts = authorization.split(" ", 1)

        if len(parts) != 2 or parts[0].lower() != "bearer":
            self.send_json(401, {
                "error": "Bearer token required"
            })
            return

        supplied_token = parts[1]

        if not secrets.compare_digest(supplied_token, ACCESS_TOKEN):
            self.send_json(401, {
                "error": "Invalid access token"
            })
            return

        self.send_json(200, {
            "message": "Access granted",
            "data": "Welcome to the protected API"
        })


def main():
    if not ACCESS_TOKEN:
        print("Set the ACCESS_TOKEN environment variable first.")
        return

    server = HTTPServer(("127.0.0.1", 8000), BearerAuthServer)

    print("Bearer authentication server running at http://127.0.0.1:8000")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
