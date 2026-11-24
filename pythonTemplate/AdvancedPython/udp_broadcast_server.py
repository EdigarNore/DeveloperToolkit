import socket

HOST = "0.0.0.0"
PORT = 5006

# Create a UDP socket
server = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

try:
    # Bind to all available network interfaces
    server.bind((HOST, PORT))

    print(f"UDP broadcast listener running on port {PORT}")
    print("Waiting for broadcast messages...")

    while True:
        # Receive a broadcast message
        message, address = server.recvfrom(1024)

        print("Message received from:", address)
        print("Message:", message.decode("utf-8"))

finally:
    server.close()
