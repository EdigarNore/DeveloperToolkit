import socket
import json

HOST = "127.0.0.1"
PORT = 5005

# Create a TCP socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    # Connect to the JSON server
    client.connect((HOST, PORT))

    # Prepare a structured request
    request = {
        "action": "greeting",
        "name": "Edgar"
    }

    # Convert the dictionary into JSON bytes
    request_data = json.dumps(request).encode("utf-8")

    # Send the request
    client.sendall(request_data)

    # Receive the server response
    response_data = client.recv(4096)

    # Convert JSON response into a Python dictionary
    response = json.loads(response_data.decode("utf-8"))

    print("Server response:")
    print("Status:", response["status"])
    print("Message:", response["message"])

except ConnectionRefusedError:
    print("Could not connect. Start the JSON server first.")

finally:
    client.close()
