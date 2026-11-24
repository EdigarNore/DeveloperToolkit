import socket
import threading

HOST = "127.0.0.1"
PORT = 5002


def handle_client(connection, address):
    print(f"Connected to client: {address}")

    try:
        while True:
            message = connection.recv(1024)

            if not message:
                break

            decoded_message = message.decode("utf-8")

            print(f"Client {address}: {decoded_message}")

            response = f"Server received: {decoded_message}"

            connection.sendall(response.encode("utf-8"))

    except ConnectionError:
        print(f"Connection lost: {address}")

    finally:
        connection.close()
        print(f"Client disconnected: {address}")


# Create the TCP server
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    server.bind((HOST, PORT))
    server.listen()

    print(f"Server listening on {HOST}:{PORT}")

    while True:
        # Accept a new client
        connection, address = server.accept()

        # Create a separate thread for that client
        client_thread = threading.Thread(
            target=handle_client,
            args=(connection, address)
        )

        client_thread.start()

except KeyboardInterrupt:
    print("\nServer shutting down.")

finally:
    server.close()
