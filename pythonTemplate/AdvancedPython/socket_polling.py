
import select
import socket


def main():
    # Create a pair of connected sockets for demonstration.
    server_socket, client_socket = socket.socketpair()

    try:
        poller = select.poll()

        # Monitor the server socket for incoming data.
        poller.register(server_socket, select.POLLIN)

        # Send data through the client socket.
        client_socket.sendall(b"Hello from the client!")

        # Wait up to 5 seconds for socket activity.
        events = poller.poll(5000)

        if events:
            for file_descriptor, event in events:
                if event & select.POLLIN:
                    message = server_socket.recv(1024)
                    print("Received:", message.decode())
        else:
            print("No socket activity detected.")

    finally:
        server_socket.close()
        client_socket.close()


if __name__ == "__main__":
    main()
