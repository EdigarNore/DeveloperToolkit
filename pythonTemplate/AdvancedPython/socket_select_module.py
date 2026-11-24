import select
import socket

HOST = "127.0.0.1"
PORT = 5023

server = socket.socket(
    socket.AF_INET,
    socket.SOCK_STREAM
)

server.setsockopt(
    socket.SOL_SOCKET,
    socket.SO_REUSEADDR,
    1
)

server.bind((HOST, PORT))
server.listen()
server.setblocking(False)

print(f"Server listening on {HOST}:{PORT}")

inputs = [server]
outputs = []

try:
    while True:
        readable, writable, exceptional = select.select(
            inputs,
            outputs,
            inputs,
            1
        )

        for sock in readable:
            if sock is server:
                connection, address = server.accept()
                connection.setblocking(False)

                inputs.append(connection)

                print("Client connected:", address)

            else:
                data = sock.recv(1024)

                if data:
                    print("Received:", data.decode("utf-8", errors="replace"))
                    sock.sendall(b"Message received!")

                else:
                    print("Client disconnected.")

                    inputs.remove(sock)
                    sock.close()

        for sock in exceptional:
            print("Socket exception detected.")

            if sock in inputs:
                inputs.remove(sock)

            sock.close()

except KeyboardInterrupt:
    print("\nServer shutting down.")

finally:
    for sock in inputs:
        sock.close()

    server.close()
