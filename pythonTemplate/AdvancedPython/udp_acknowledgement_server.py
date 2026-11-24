import socket
import json

HOST = "127.0.0.1"
PORT = 5012

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind((HOST, PORT))

print(f"UDP acknowledgement server listening on port {PORT}")

try:
    while True:
        data, client_address = server.recvfrom(1024)

        try:
            packet = json.loads(data.decode("utf-8"))

            message_id = packet.get("message_id")
            message = packet.get("message")

            if not isinstance(message_id, int) or isinstance(message_id, bool):
                print("Invalid message ID.")
                continue

            if not isinstance(message, str):
                print("Invalid message content.")
                continue

            print(f"Received message {message_id}: {message}")

            acknowledgement = {
                "message_id": message_id,
                "status": "received"
            }

            response = json.dumps(acknowledgement)

            server.sendto(
                response.encode("utf-8"),
                client_address
            )

            print(f"Sent acknowledgement for message {message_id}")

        except (UnicodeDecodeError, json.JSONDecodeError):
            print("Invalid message received.")

except KeyboardInterrupt:
    print("\nServer shutting down.")

finally:
    server.close()
