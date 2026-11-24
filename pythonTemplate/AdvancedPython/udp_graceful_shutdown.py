import socket

HOST = "127.0.0.1"
PORT = 5018

server = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

server.bind((HOST, PORT))
server.settimeout(1)

running = True

print(f"UDP server running on {HOST}:{PORT}")
print("Press CTRL+C to stop the server.")

try:
    while running:
        try:
            data, address = server.recvfrom(1024)

            message = data.decode("utf-8", errors="replace")

            print(f"Received from {address}: {message}")

        except socket.timeout:
            # Allows the loop to periodically check its state
            continue

except KeyboardInterrupt:
    print("\nShutdown requested.")

finally:
    server.close()
    print("Socket closed. Server stopped safely.")
