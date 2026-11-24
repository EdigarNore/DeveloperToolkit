import selectors
import socket

selector = selectors.DefaultSelector()

HOST = "127.0.0.1"
PORT = 5022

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

def accept_connection(server_socket):
    connection, address = server_socket.accept()

    print("Client connected:", address)

    connection.setblocking(False)

    selector.register(
        connection,
        selectors.EVENT_READ,
        receive_data
    )

def receive_data(connection):
    data = connection.recv(1024)

    if data:
        print("Received:", data.decode("utf-8", errors="replace"))

        connection.sendall(b"Message received!")

    else:
        print("Client disconnected.")
        selector.unregister(connection)
        connection.close()

selector.register(
    server,
    selectors.EVENT_READ,
    accept_connection
)

print(f"Selector server listening on {HOST}:{PORT}")

try:
    while True:
        events = selector.select()

        for key, mask in events:
            callback = key.data
            callback(key.fileobj)

except KeyboardInterrupt:
    print("\nServer shutting down.")

finally:
    for key in list(selector.get_map().values()):
        selector.unregister(key.fileobj)
        key.fileobj.close()

    selector.close()
