import socket

client = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

destinations = [
    ("127.0.0.1", 5014),
    ("127.0.0.1", 5015)
]

try:
    for address in destinations:
        message = f"Hello server on port {address[1]}!"

        client.sendto(
            message.encode("utf-8"),
            address
        )

        print(f"Message sent to {address}")

finally:
    client.close()
