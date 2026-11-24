
from http.server import BaseHTTPRequestHandler, HTTPServer
import json


class RequestHandler(BaseHTTPRequestHandler):

    def do_POST(self):
        # Read the size of the incoming request body.
        content_length = int(self.headers.get("Content-Length", 0))

        # Read the submitted data.
        body = self.rfile.read(content_length)

        try:
            data = json.loads(body.decode("utf-8"))

            name = data.get("name", "Unknown")
            email = data.get("email", "Not provided")

            print("Received registration:")
            print("Name:", name)
            print("Email:", email)

            response = {
                "message": "Registration received successfully!",
                "name": name
            }

            response_body = json.dumps(response).encode("utf-8")

            self.send_response(200)
            self.send_header("Content-Type", "application/json")
            self.send_header("Content-Length", str(len(response_body)))
            self.end_headers()

            self.wfile.write(response_body)

        except (json.JSONDecodeError, UnicodeDecodeError):
            self.send_error(400, "Invalid JSON data")


def main():
    host = "127.0.0.1"
    port = 8000

    server = HTTPServer((host, port), RequestHandler)

    print(f"POST server running at http://{host}:{port}")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
