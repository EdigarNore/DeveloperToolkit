
from http.server import BaseHTTPRequestHandler, HTTPServer
import json


students = [
    {"id": 1, "name": "Edgar"},
    {"id": 2, "name": "Brian"}
]


class StudentAPI(BaseHTTPRequestHandler):

    def send_json(self, status, data):
        body = json.dumps(data).encode("utf-8")

        self.send_response(status)
        self.send_header("Content-Type", "application/json")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def read_json(self):
        length = int(self.headers.get("Content-Length", 0))

        if length <= 0 or length > 10000:
            raise ValueError("Invalid request size")

        data = json.loads(self.rfile.read(length).decode("utf-8"))

        if not isinstance(data, dict):
            raise ValueError("Expected a JSON object")

        return data

    def do_GET(self):
        if self.path == "/students":
            self.send_json(200, students)
            return

        self.send_json(404, {"error": "Endpoint not found"})

    def do_POST(self):
        if self.path != "/students":
            self.send_json(404, {"error": "Endpoint not found"})
            return

        try:
            data = self.read_json()
            name = data.get("name")

            if not isinstance(name, str) or not name.strip():
                self.send_json(400, {"error": "Valid name required"})
                return

            new_student = {
                "id": max((s["id"] for s in students), default=0) + 1,
                "name": name.strip()
            }

            students.append(new_student)
            self.send_json(201, new_student)

        except (ValueError, json.JSONDecodeError, UnicodeDecodeError):
            self.send_json(400, {"error": "Invalid request data"})

    def do_PUT(self):
        try:
            student_id = int(self.path.split("/")[-1])
            data = self.read_json()

            student = next(
                (s for s in students if s["id"] == student_id),
                None
            )

            if student is None:
                self.send_json(404, {"error": "Student not found"})
                return

            name = data.get("name")

            if not isinstance(name, str) or not name.strip():
                self.send_json(400, {"error": "Valid name required"})
                return

            student["name"] = name.strip()
            self.send_json(200, student)

        except (ValueError, json.JSONDecodeError, UnicodeDecodeError):
            self.send_json(400, {"error": "Invalid request data"})

    def do_DELETE(self):
        try:
            student_id = int(self.path.split("/")[-1])

            student = next(
                (s for s in students if s["id"] == student_id),
                None
            )

            if student is None:
                self.send_json(404, {"error": "Student not found"})
                return

            students.remove(student)
            self.send_json(200, {"message": "Student deleted"})

        except ValueError:
            self.send_json(400, {"error": "Invalid student ID"})


def main():
    server = HTTPServer(("127.0.0.1", 8000), StudentAPI)

    print("CRUD API running at http://127.0.0.1:8000")

    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopping server...")
    finally:
        server.server_close()


if __name__ == "__main__":
    main()
