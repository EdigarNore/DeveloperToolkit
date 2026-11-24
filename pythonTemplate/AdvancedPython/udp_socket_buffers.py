import socket

client = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

try:
    # Read the default buffer sizes
    receive_buffer = client.getsockopt(
        socket.SOL_SOCKET,
        socket.SO_RCVBUF
    )

    send_buffer = client.getsockopt(
        socket.SOL_SOCKET,
        socket.SO_SNDBUF
    )

    print("Default socket buffer sizes:")
    print("Receive buffer:", receive_buffer, "bytes")
    print("Send buffer:", send_buffer, "bytes")

    # Request larger buffer sizes
    client.setsockopt(
        socket.SOL_SOCKET,
        socket.SO_RCVBUF,
        65536
    )

    client.setsockopt(
        socket.SOL_SOCKET,
        socket.SO_SNDBUF,
        65536
    )

    # Read the updated sizes
    print("\nUpdated socket buffer sizes:")

    print(
        "Receive buffer:",
        client.getsockopt(socket.SOL_SOCKET, socket.SO_RCVBUF)
    )

    print(
        "Send buffer:",
        client.getsockopt(socket.SOL_SOCKET, socket.SO_SNDBUF)
    )

finally:
    client.close()
