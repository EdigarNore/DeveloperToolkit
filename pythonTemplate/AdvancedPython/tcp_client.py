import socket

HOST = "127.0.0.1"
PORT = 5000

# Create a TCP socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    # Connect to the TCP server
    client.connect((HOST, PORT))

    print("Connected to the server!")

    # Send a message
    client.sendall(b"Hello from the TCP client!")

    # Receive the server's response
    response = client.recv(1024)

    print("Server response:", response.decode("utf-8"))

except ConnectionRefusedError:
    print("Could not connect. Make sure the TCP server is running.")

finally:
    client.close()
