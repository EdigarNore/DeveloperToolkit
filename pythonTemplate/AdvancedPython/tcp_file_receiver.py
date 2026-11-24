import socket
from pathlib import Path

HOST = "127.0.0.1"
PORT = 5004

# Choose where the received file will be saved
OUTPUT_FILE = Path("received_sample.txt")

# Create a TCP server socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

try:
    server.bind((HOST, PORT))
    server.listen(1)

    print(f"File receiver listening on {HOST}:{PORT}")
    print("Waiting for a client...")

    connection, address = server.accept()

    with connection:
        print("Connected to:", address)

        # Receive the file in chunks
        with OUTPUT_FILE.open("wb") as file:
            while True:
                chunk = connection.recv(4096)

                if not chunk:
                    break

                file.write(chunk)

        print("File received successfully!")
        print("Saved as:", OUTPUT_FILE.resolve())

finally:
    server.close()
