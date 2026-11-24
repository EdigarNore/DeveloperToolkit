
from http.server import BaseHTTPRequestHandler, HTTPServer
import os
import json
import secrets


# Read the API key from an environment variable.
API_KEY = os.getenv("API_KEY")


class APIKeyServer(BaseHTTPRequestHandler):

    def send_json(self, status, data):
        body = json.dumps(data).encode("utf-8")

        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()

        self.wfile.write(body)

    def do_GET(self):

        # Read the API key from the request header.
        supplied_key = self.headers.get("X-API-Key", "")

        if not API_KEY:
            self.send_json(500, {
                "error": "Server authentication is not configured"
            })
            return

        # Compare credentials safely.
        if not secrets.compare_digest(supplied_key, API_KEY):
            self.send_json(401, {
                "error": "Invalid or missing API key"
            })
            return

        self.send_json(200, {
            "message": "Authentication successful",
            "data": "Welcome to the protected API"
        })


def main():
    if not API_KEY:
        print("Set the API_KEY environment variable first.")
        return

    server = HTTPServer(("127.0.0.1", 8000), APIKeyServer)

    print("Protected API running at http://127.0.0.1:8000")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
