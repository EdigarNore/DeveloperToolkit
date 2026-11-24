import socket
import json

HOST = "127.0.0.1"
PORT = 5010

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind((HOST, PORT))

print(f"UDP validation server listening on port {PORT}")

try:
    while True:
        data, address = server.recvfrom(2048)

        try:
            message = json.loads(data.decode("utf-8"))

            if not isinstance(message, dict):
                print("Invalid message: Expected a JSON object.")
                continue

            if "username" not in message or "message" not in message:
                print("Invalid message: Required fields are missing.")
                continue

            if not isinstance(message["username"], str):
                print("Invalid message: Username must be text.")
                continue

            if not isinstance(message["message"], str):
                print("Invalid message: Message must be text.")
                continue

            print("Valid message received!")
            print("Sender:", address)
            print("Username:", message["username"])
            print("Message:", message["message"])

        except (UnicodeDecodeError, json.JSONDecodeError):
            print("Invalid message: Could not decode JSON.")

except KeyboardInterrupt:
    print("\nServer shutting down.")

finally:
    server.close()
