import socket
import json

HOST = "127.0.0.1"
PORT = 5013

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind((HOST, PORT))

# Keep track of messages already processed
processed_messages = set()

print(f"UDP duplicate detection server listening on port {PORT}")

try:
    while True:
        data, address = server.recvfrom(1024)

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

            if message_id in processed_messages:
                print(f"Duplicate message detected: {message_id}")

            else:
                processed_messages.add(message_id)

                print(f"Processing message {message_id}: {message}")

            # Acknowledge both new and duplicate messages
            acknowledgement = {
                "message_id": message_id,
                "status": "received"
            }

            server.sendto(
                json.dumps(acknowledgement).encode("utf-8"),
                address
            )

        except (UnicodeDecodeError, json.JSONDecodeError):
            print("Invalid packet received.")

except KeyboardInterrupt:
    print("\nServer shutting down.")

finally:
    server.close()
