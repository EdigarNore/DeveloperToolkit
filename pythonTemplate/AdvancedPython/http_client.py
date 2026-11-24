
import http.client


def main():
    connection = http.client.HTTPSConnection("example.com", timeout=10)

    try:
        # Send an HTTP GET request.
        connection.request("GET", "/")

        # Receive the server's response.
        response = connection.getresponse()

        print("Status code:", response.status)
        print("Reason:", response.reason)
        print("Content type:", response.getheader("Content-Type"))

        # Read the response body.
        body = response.read().decode("utf-8", errors="replace")

        print("\nResponse body:")
        print(body[:1000])

    except OSError as error:
        print("Request failed:", error)

    finally:
        connection.close()


if __name__ == "__main__":
    main()
