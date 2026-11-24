
import http.client
import json


HOST = "127.0.0.1"
PORT = 8000


def get_students():
    connection = http.client.HTTPConnection(HOST, PORT)

    try:
        connection.request("GET", "/students")

        response = connection.getresponse()
        data = response.read().decode("utf-8")

        print("\nGET Response:", response.status)
        print(json.dumps(json.loads(data), indent=4))

    finally:
        connection.close()


def create_student(name):
    connection = http.client.HTTPConnection(HOST, PORT)

    try:
        student = {"name": name}

        body = json.dumps(student).encode("utf-8")

        connection.request(
            "POST",
            "/students",
            body=body,
            headers={"Content-Type": "application/json"}
        )

        response = connection.getresponse()
        data = response.read().decode("utf-8")

        print("\nPOST Response:", response.status)
        print(json.dumps(json.loads(data), indent=4))

    finally:
        connection.close()


def main():
    # Retrieve existing students.
    get_students()

    # Register a new student.
    create_student("Michael")

    # Retrieve students again.
    get_students()


if __name__ == "__main__":
    main()
