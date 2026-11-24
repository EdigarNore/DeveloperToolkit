import socket

HOST = "127.0.0.1"
PORT = 5001

# Create a UDP socket
server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

try:
    # Bind the server to an address and port
    server.bind((HOST, PORT))

    print(f"UDP server listening on {HOST}:{PORT}")
    print("Waiting for messages...")

    # Receive a message and the sender's address
    message, client_address = server.recvfrom(1024)

    print("Client address:", client_address)
    print("Client message:", message.decode("utf-8"))

    # Send a response to the client
    server.sendto(
        b"Hello from the UDP server!",
        client_address
    )

finally:
    server.close()
