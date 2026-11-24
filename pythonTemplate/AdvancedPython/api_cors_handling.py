from http.server import BaseHTTPRequestHandler, HTTPServer
import json


ALLOWED_ORIGIN = "http://localhost:3000"


class APIHandler(BaseHTTPRequestHandler):

    def send_json(self, data, status=200):
        response = json.dumps(data).encode("utf-8")

        self.send_response(status)

        self.send_header(
            "Content-Type",
            "application/json"
        )

        self.send_header(
            "Access-Control-Allow-Origin",
            ALLOWED_ORIGIN
        )

        self.send_header(
            "Content-Length",
            str(len(response))
        )

        self.end_headers()
        self.wfile.write(response)

    def do_OPTIONS(self):
        self.send_response(204)

        self.send_header(
            "Access-Control-Allow-Origin",
            ALLOWED_ORIGIN
        )

        self.send_header(
            "Access-Control-Allow-Methods",
            "GET, POST, OPTIONS"
        )

        self.send_header(
            "Access-Control-Allow-Headers",
            "Content-Type, Authorization"
        )

        self.end_headers()

    def do_GET(self):
        if self.path == "/api/user":
            self.send_json({
                "id": 101,
                "name": "Edgar",
                "role": "Developer"
            })
        else:
            self.send_json(
                {"error": "Endpoint not found"},
                status=404
            )


def main():
    server = HTTPServer(
        ("localhost", 8000),
        APIHandler
    )

    print("API running at http://localhost:8000")
    print("Allowed frontend:", ALLOWED_ORIGIN)

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nServer shutting down.")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
