
from http.server import BaseHTTPRequestHandler, HTTPServer
import json


students = [
    {"id": 1, "name": "Edgar", "email": "edgar@example.com"},
    {"id": 2, "name": "Brian", "email": "brian@example.com"}
]


class StudentAPI(BaseHTTPRequestHandler):

    def send_json(self, status, data):
        body = json.dumps(data).encode("utf-8")

        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()

        self.wfile.write(body)

    def do_PATCH(self):
        try:
            # Extract the student ID from the URL.
            student_id = int(self.path.split("/")[-1])

            # Find the student.
            student = next(
                (s for s in students if s["id"] == student_id),
                None
            )

            if student is None:
                self.send_json(404, {"error": "Student not found"})
                return

            # Read the submitted JSON.
            length = int(self.headers.get("Content-Length", 0))

            if length <= 0 or length > 10000:
                self.send_json(400, {"error": "Invalid request size"})
                return

            data = json.loads(
                self.rfile.read(length).decode("utf-8")
            )

            if not isinstance(data, dict):
                self.send_json(400, {"error": "Expected a JSON object"})
                return

            # Update only the fields supplied.
            allowed_fields = {"name", "email"}

            if not data or not set(data).issubset(allowed_fields):
                self.send_json(400, {"error": "Invalid fields"})
                return

            for field, value in data.items():
                if not isinstance(value, str) or not value.strip():
                    self.send_json(400, {"error": f"Invalid {field}"})
                    return

            student.update({
                field: value.strip()
                for field, value in data.items()
            })

            self.send_json(200, student)

        except (ValueError, json.JSONDecodeError, UnicodeDecodeError):
            self.send_json(400, {"error": "Invalid request data"})


def main():
    server = HTTPServer(("127.0.0.1", 8000), StudentAPI)

    print("PATCH API running at http://127.0.0.1:8000")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
