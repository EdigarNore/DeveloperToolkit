import socket

HOST = "127.0.0.1"
PORT = 5002

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    # Set a connection timeout of 5 seconds
    client.settimeout(5)

    print("Connecting to server...")

    client.connect((HOST, PORT))

    print("Connected successfully!")

    # Send a message
    client.sendall(b"Hello server!")

    # Wait for a response
    response = client.recv(1024)

    print("Server response:", response.decode("utf-8"))

except socket.timeout:
    print("Connection or response timed out.")

except ConnectionRefusedError:
    print("Server is not running.")

except OSError as error:
    print("Network error:", error)

finally:
    client.close()
    print("Socket closed.")
