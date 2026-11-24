import socket

HOST = "127.0.0.1"
PORT = 5001

# Create a UDP socket
client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

try:
    # Send a message to the UDP server
    message = "Hello from the UDP client!"

    client.sendto(
        message.encode("utf-8"),
        (HOST, PORT)
    )

    print("Message sent to server!")

    # Receive the server's response
    response, server_address = client.recvfrom(1024)

    print("Server address:", server_address)
    print("Server response:", response.decode("utf-8"))

finally:
    client.close()
