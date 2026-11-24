import json
import logging
import uuid
from http.server import BaseHTTPRequestHandler, HTTPServer


logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

logger = logging.getLogger(__name__)


class APIHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        # Generate a unique ID for this request.
        request_id = str(uuid.uuid4())

        logger.info(
            "Request received | ID: %s | Path: %s",
            request_id,
            self.path
        )

        response_data = {
            "success": True,
            "message": "Request processed successfully.",
            "request_id": request_id
        }

        response = json.dumps(response_data).encode("utf-8")

        self.send_response(200)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(response)))
        self.send_header("X-Request-ID", request_id)
        self.end_headers()

        self.wfile.write(response)

        logger.info(
            "Request completed | ID: %s",
            request_id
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
