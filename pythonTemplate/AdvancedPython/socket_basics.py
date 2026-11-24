import socket

# Create a pair of connected sockets
server_socket, client_socket = socket.socketpair()

try:
    # Send a message from one socket
    client_socket.sendall(b"Hello from the client!")

    # Receive the message from the other socket
    message = server_socket.recv(1024)

    print("Message received:", message.decode("utf-8"))

    # Send a response
    server_socket.sendall(b"Hello from the server!")

    response = client_socket.recv(1024)

    print("Server response:", response.decode("utf-8"))

finally:
    # Close both sockets
    server_socket.close()
    client_socket.close()
