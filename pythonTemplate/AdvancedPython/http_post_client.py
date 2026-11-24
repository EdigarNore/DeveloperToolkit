
import http.client
import json


def main():
    host = "127.0.0.1"
    port = 8000

    # Data we want to send to the server.
    registration = {
        "name": "Edgar",
        "email": "edgar@example.com"
    }

    # Convert the dictionary into JSON bytes.
    request_body = json.dumps(registration).encode("utf-8")

    connection = http.client.HTTPConnection(host, port, timeout=10)

    try:
        # Send the POST request.
        connection.request(
            "POST",
            "/",
            body=request_body,
            headers={
                "Content-Type": "application/json",
                "Content-Length": str(len(request_body))
            }
        )

        # Receive the server's response.
        response = connection.getresponse()

        response_body = response.read().decode("utf-8")

        print("Status code:", response.status)
        print("Server response:", response_body)

    except OSError as error:
        print("Request failed:", error)

    finally:
        connection.close()


if __name__ == "__main__":
    main()
