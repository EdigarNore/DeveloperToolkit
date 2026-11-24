import socket

HOST = "127.0.0.1"
PORT = 5020

server1 = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

server2 = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

try:
    # Enable address reuse on both sockets
    server1.setsockopt(
        socket.SOL_SOCKET,
        socket.SO_REUSEADDR,
        1
    )

    server2.setsockopt(
        socket.SOL_SOCKET,
        socket.SO_REUSEADDR,
        1
    )

    # Bind both sockets to the same address and port
    server1.bind((HOST, PORT))
    print("First socket bound successfully.")

    server2.bind((HOST, PORT))
    print("Second socket bound successfully.")

except OSError as error:
    print("Socket binding failed:", error)

finally:
    server1.close()
    server2.close()
    print("Both sockets closed.")
