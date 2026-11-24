import socket

HOST = "127.0.0.1"
PORT = 5000

# Create a TCP socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    # Bind the server to an address and port
    server.bind((HOST, PORT))

    # Start listening for connections
    server.listen()

    print(f"Server listening on {HOST}:{PORT}")
    print("Waiting for a client connection...")

    # Accept an incoming connection
    connection, address = server.accept()

    with connection:
        print("Connected by:", address)

        # Receive a message from the client
        message = connection.recv(1024)

        print("Client says:", message.decode("utf-8"))

        # Send a response
        connection.sendall(b"Hello from the TCP server!")

finally:
    server.close()
