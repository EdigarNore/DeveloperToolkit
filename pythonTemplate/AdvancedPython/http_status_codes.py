
from http.server import BaseHTTPRequestHandler, HTTPServer
import json


class StatusCodeServer(BaseHTTPRequestHandler):

    def send_json(self, status_code, message):
        body = json.dumps({
            "status": status_code,
            "message": message
        }).encode("utf-8")

        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()

        self.wfile.write(body)

    def do_GET(self):

        if self.path == "/success":
            self.send_json(200, "Request successful")

        elif self.path == "/created":
            self.send_json(201, "Resource created")

        elif self.path == "/bad-request":
            self.send_json(400, "Invalid request")

        elif self.path == "/unauthorized":
            self.send_json(401, "Authentication required")

        elif self.path == "/forbidden":
            self.send_json(403, "Access denied")

        elif self.path == "/not-found":
            self.send_json(404, "Resource not found")

        elif self.path == "/server-error":
            self.send_json(500, "Internal server error")

        else:
            self.send_json(404, "Endpoint not found")


def main():
    server = HTTPServer(("127.0.0.1", 8000), StatusCodeServer)

    print("Status code server running at http://127.0.0.1:8000")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
