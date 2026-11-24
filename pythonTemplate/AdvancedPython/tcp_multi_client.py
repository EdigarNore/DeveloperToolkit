import socket

HOST = "127.0.0.1"
PORT = 5002

# Create a TCP socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    # Connect to the multi-client server
    client.connect((HOST, PORT))

    print("Connected to the server!")
    print("Type 'exit' to disconnect.\n")

    while True:
        # Get a message from the user
        message = input("You: ")

        if message.lower() == "exit":
            break

        # Send the message
        client.sendall(message.encode("utf-8"))

        # Receive the server's response
        response = client.recv(1024)

        print("Server:", response.decode("utf-8"))

except ConnectionRefusedError:
    print("Could not connect. Start the server first.")

finally:
    client.close()
    print("Disconnected from the server.")
