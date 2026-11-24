
from http.server import BaseHTTPRequestHandler, HTTPServer


class RequestHandler(BaseHTTPRequestHandler):

    def do_GET(self):
        # Prepare the response body.
        message = "Welcome to my Python HTTP Server!"

        # Send the HTTP status code.
        self.send_response(200)

        # Send response headers.
        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(message.encode("utf-8"))))

        # Finish the headers.
        self.end_headers()

        # Send the response body.
        self.wfile.write(message.encode("utf-8"))


def main():
    host = "127.0.0.1"
    port = 8000

    server = HTTPServer((host, port), RequestHandler)

    print(f"Server running at http://{host}:{port}")
    print("Press Ctrl+C to stop the server.")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
