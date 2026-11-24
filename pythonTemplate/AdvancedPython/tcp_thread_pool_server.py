import socket
from concurrent.futures import ThreadPoolExecutor

HOST = "127.0.0.1"
PORT = 5003

MAX_WORKERS = 10


def handle_client(connection, address):
    print(f"Connected: {address}")

    try:
        with connection:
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
        print(f"Disconnected: {address}")


# Create the TCP server
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

try:
    server.bind((HOST, PORT))
    server.listen()

    print(f"Server listening on {HOST}:{PORT}")
    print(f"Maximum worker threads: {MAX_WORKERS}")

    # Create a thread pool
    with ThreadPoolExecutor(max_workers=MAX_WORKERS) as executor:

        while True:
            connection, address = server.accept()

            # Submit the client handler to the thread pool
            executor.submit(
                handle_client,
                connection,
                address
            )

except KeyboardInterrupt:
    print("\nServer shutting down.")

finally:
    server.close()
