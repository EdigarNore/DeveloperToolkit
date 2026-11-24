
from http.server import BaseHTTPRequestHandler, HTTPServer
import base64
import os
import secrets
import json


USERNAME = os.getenv("API_USERNAME")
PASSWORD = os.getenv("API_PASSWORD")


class BasicAuthServer(BaseHTTPRequestHandler):

    def send_json(self, status, data, headers=None):
        body = json.dumps(data).encode("utf-8")

        self.send_response(status)

        if headers:
            for name, value in headers.items():
                self.send_header(name, value)

        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()

        self.wfile.write(body)

    def do_GET(self):

        if not USERNAME or not PASSWORD:
            self.send_json(500, {
                "error": "Server authentication is not configured"
            })
            return

        authorization = self.headers.get("Authorization", "")
        parts = authorization.split(" ", 1)

        if len(parts) != 2 or parts[0].lower() != "basic":
            self.send_json(
                401,
                {"error": "Authentication required"},
                {"WWW-Authenticate": 'Basic realm="Protected API"'}
            )
            return

        try:
            decoded = base64.b64decode(
                parts[1],
                validate=True
            ).decode("utf-8")

            supplied_username, supplied_password = decoded.split(":", 1)

        except (ValueError, UnicodeDecodeError):
            self.send_json(
                401,
                {"error": "Invalid credentials"},
                {"WWW-Authenticate": 'Basic realm="Protected API"'}
            )
            return

        username_valid = secrets.compare_digest(
            supplied_username, USERNAME
        )

        password_valid = secrets.compare_digest(
            supplied_password, PASSWORD
        )

        if not (username_valid and password_valid):
            self.send_json(
                401,
                {"error": "Invalid username or password"},
                {"WWW-Authenticate": 'Basic realm="Protected API"'}
            )
            return

        self.send_json(200, {
            "message": "Authentication successful",
            "username": supplied_username
        })


def main():
    if not USERNAME or not PASSWORD:
        print("Set API_USERNAME and API_PASSWORD first.")
        return

    server = HTTPServer(("127.0.0.1", 8000), BasicAuthServer)

    print("Basic authentication server running at http://127.0.0.1:8000")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
