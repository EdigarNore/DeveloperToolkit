
from http.server import BaseHTTPRequestHandler, HTTPServer
from http.cookies import SimpleCookie
import secrets


class CookieServer(BaseHTTPRequestHandler):

    def do_GET(self):

        # Read cookies sent by the browser.
        cookies = SimpleCookie()
        cookies.load(self.headers.get("Cookie", ""))

        session_cookie = cookies.get("session_id")

        if session_cookie:
            message = "Welcome back! Your cookie was received."
        else:
            message = "Welcome! A new cookie has been created."

        # Generate a random identifier.
        session_id = (
            session_cookie.value
            if session_cookie
            else secrets.token_urlsafe(32)
        )

        body = message.encode("utf-8")

        self.send_response(200)

        # Send a cookie to the browser.
        self.send_header(
            "Set-Cookie",
            f"session_id={session_id}; HttpOnly; SameSite=Lax; Path=/"
        )

        self.send_header("Content-Type", "text/plain; charset=utf-8")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()

        self.wfile.write(body)


def main():
    server = HTTPServer(("127.0.0.1", 8000), CookieServer)

    print("Cookie server running at http://127.0.0.1:8000")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
