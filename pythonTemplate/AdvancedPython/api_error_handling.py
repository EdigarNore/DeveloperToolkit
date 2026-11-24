import json
from http.server import BaseHTTPRequestHandler, HTTPServer


def create_error_response(code, message, details=None):
    return {
        "success": False,
        "error": {
            "code": code,
            "message": message,
            "details": details
        }
    }


class APIHandler(BaseHTTPRequestHandler):

    def send_json(self, data, status=200):
        response = json.dumps(data).encode("utf-8")

        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(response)))
        self.end_headers()

        self.wfile.write(response)

    def do_GET(self):
        if self.path == "/api/users":
            self.send_json({
                "success": True,
                "data": [
                    {"id": 1, "name": "Edgar"},
                    {"id": 2, "name": "Brian"}
                ]
            })

        elif self.path == "/api/user":
            self.send_json(
                create_error_response(
                    "USER_NOT_FOUND",
                    "The requested user does not exist."
                ),
                status=404
            )

        else:
            self.send_json(
                create_error_response(
                    "ENDPOINT_NOT_FOUND",
                    "The requested API endpoint does not exist."
                ),
                status=404
            )


def main():
    server = HTTPServer(
        ("localhost", 8000),
        APIHandler
    )

    print("API running at http://localhost:8000")

    try:
        server.serve_forever()

    except KeyboardInterrupt:
        print("\nShutting down server.")

    finally:
        server.server_close()


if __name__ == "__main__":
    main()
