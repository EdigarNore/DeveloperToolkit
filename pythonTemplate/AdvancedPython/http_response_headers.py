
from http.server import BaseHTTPRequestHandler, HTTPServer
import json


class ResponseHeaderServer(BaseHTTPRequestHandler):

    def do_GET(self):

        response = {
            "message": "Welcome to the TRG API",
            "status": "success"
        }

        body = json.dumps(response).encode("utf-8")

        # Send HTTP status.
        self.send_response(200)

        # Send response headers.
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.send_header("X-Application", "TRG")

        # Finish headers.
        self.end_headers()

        # Send response body.
        self.wfile.write(body)


def main():
    server = HTTPServer(("127.0.0.1", 8000), ResponseHeaderServer)

    print("Response header server running at http://127.0.0.1:8000")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
