import socket
import json

HOST = "127.0.0.1"
PORT = 5012

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
client.settimeout(5)

message_packet = {
    "message_id": 1,
    "message": "Hello UDP server!"
}

try:
    # Convert the message into JSON bytes
    data = json.dumps(message_packet).encode("utf-8")

    # Send the message to the server
    client.sendto(data, (HOST, PORT))

    print("Message sent. Waiting for acknowledgement...")

    # Receive the server's acknowledgement
    response, server_address = client.recvfrom(1024)

    acknowledgement = json.loads(response.decode("utf-8"))

    if (
        acknowledgement.get("message_id") == message_packet["message_id"]
        and acknowledgement.get("status") == "received"
    ):
        print("Server successfully acknowledged the message!")

    else:
        print("Invalid acknowledgement received.")

except socket.timeout:
    print("No acknowledgement received. Request timed out.")

except (UnicodeDecodeError, json.JSONDecodeError):
    print("Invalid response received from server.")

finally:
    client.close()
