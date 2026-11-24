
from http.server import BaseHTTPRequestHandler, HTTPServer
import json


# Temporary in-memory data.
students = [
    {"id": 1, "name": "Edgar"},
    {"id": 2, "name": "Brian"}
]


class StudentAPI(BaseHTTPRequestHandler):

    def send_json(self, status_code, data):
        response = json.dumps(data).encode("utf-8")

        self.send_response(status_code)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(response)))
        self.end_headers()

        self.wfile.write(response)

    # GET: Retrieve students.
    def do_GET(self):
        if self.path == "/students":
            self.send_json(200, students)

        else:
            self.send_json(404, {"error": "Endpoint not found"})

    # POST: Create a student.
    def do_POST(self):
        if self.path != "/students":
            self.send_json(404, {"error": "Endpoint not found"})
            return

        try:
            content_length = int(self.headers.get("Content-Length", 0))

            if content_length <= 0 or content_length > 10000:
                self.send_json(400, {"error": "Invalid request size"})
                return

            data = json.loads(
                self.rfile.read(content_length).decode("utf-8")
            )

            if not isinstance(data, dict):
                self.send_json(400, {"error": "Expected a JSON object"})
                return

            name = data.get("name")

            if not isinstance(name, str) or not name.strip():
                self.send_json(400, {"error": "A valid name is required"})
                return

            new_student = {
                "id": len(students) + 1,
                "name": name.strip()
            }

            students.append(new_student)

            self.send_json(201, new_student)

        except (json.JSONDecodeError, UnicodeDecodeError):
            self.send_json(400, {"error": "Invalid JSON data"})


def main():
    server = HTTPServer(("127.0.0.1", 8000), StudentAPI)

    print("Student API running at http://127.0.0.1:8000")
    print("Available endpoint: /students")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping API...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
