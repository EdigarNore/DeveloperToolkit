import socket

HOST = "127.0.0.1"
PORT = 5021

server = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

server.bind((HOST, PORT))

# Enable non-blocking mode
server.setblocking(False)

print(f"UDP server listening on {HOST}:{PORT}")

try:
    while True:
        try:
            data, address = server.recvfrom(1024)

            message = data.decode("utf-8", errors="replace")

            print("Message received:", message)
            print("Sender:", address)

        except BlockingIOError:
            print("No message available right now.")

except KeyboardInterrupt:
    print("\nServer shutting down.")

finally:
    server.close()
