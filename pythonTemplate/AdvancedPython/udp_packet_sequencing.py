import socket
import json

HOST = "127.0.0.1"
PORT = 5011

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind((HOST, PORT))

expected_sequence = 1

print(f"UDP sequencing server listening on port {PORT}")

try:
    while True:
        data, address = server.recvfrom(1024)

        try:
            packet = json.loads(data.decode("utf-8"))

            sequence = packet.get("sequence")
            message = packet.get("message")

            if not isinstance(sequence, int) or isinstance(sequence, bool):
                print("Invalid sequence number.")
                continue

            if sequence == expected_sequence:
                print(f"Received packet {sequence}: {message}")
                expected_sequence += 1

            elif sequence > expected_sequence:
                print(f"Missing packet(s)! Expected {expected_sequence}, got {sequence}")
                expected_sequence = sequence + 1

            else:
                print(f"Out-of-order or duplicate packet: {sequence}")

        except (UnicodeDecodeError, json.JSONDecodeError):
            print("Invalid packet received.")

except KeyboardInterrupt:
    print("\nServer shutting down.")

finally:
    server.close()
