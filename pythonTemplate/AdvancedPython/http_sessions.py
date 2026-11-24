
from http.server import BaseHTTPRequestHandler, HTTPServer
from http.cookies import SimpleCookie
import secrets
import json


# Temporary server-side session storage.
sessions = {}


class SessionServer(BaseHTTPRequestHandler):

    def get_session(self):
        cookies = SimpleCookie()
        cookies.load(self.headers.get("Cookie", ""))

        cookie = cookies.get("session_id")

        if cookie:
            session_id = cookie.value

            if session_id in sessions:
                return session_id, sessions[session_id]

        # Create a new session.
        session_id = secrets.token_urlsafe(32)

        sessions[session_id] = {
            "username": "Guest",
            "visits": 0
        }

        return session_id, sessions[session_id]

    def send_json(self, status, data, session_id):
        body = json.dumps(data).encode("utf-8")

        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))

        self.send_header(
            "Set-Cookie",
            f"session_id={session_id}; HttpOnly; SameSite=Lax; Path=/"
        )

        self.end_headers()
        self.wfile.write(body)

    def do_GET(self):
        session_id, session = self.get_session()

        session["visits"] += 1

        self.send_json(
            200,
            {
                "username": session["username"],
                "visits": session["visits"]
            },
            session_id
        )


def main():
    server = HTTPServer(("127.0.0.1", 8000), SessionServer)

    print("Session server running at http://127.0.0.1:8000")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
