from http.server import BaseHTTPRequestHandler, HTTPServer
import json


class APIHandler(BaseHTTPRequestHandler):

    def send_json(self, data, status=200):
        response = json.dumps(data).encode("utf-8")

        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(response)))
        self.end_headers()

        self.wfile.write(response)

    def do_GET(self):

        if self.path == "/api/v1/user":
            user = {
                "id": 101,
                "name": "Edgar"
            }

            self.send_json(user)

        elif self.path == "/api/v2/user":
            user = {
                "id": 101,
                "name": "Edgar",
                "role": "Developer",
                "account_status": "active"
            }

            self.send_json(user)

        else:
            self.send_json(
                {"error": "API endpoint not found"},
                status=404
            )


def main():
    server = HTTPServer(
        ("localhost", 8000),
        APIHandler
    )

    print("API server running at http://localhost:8000")
    print("Version 1: http://localhost:8000/api/v1/user")
    print("Version 2: http://localhost:8000/api/v2/user")

    try:
        server.serve_forever()

    except KeyboardInterrupt:
        print("\nShutting down server.")

    finally:
        server.server_close()


if __name__ == "__main__":
    main()
