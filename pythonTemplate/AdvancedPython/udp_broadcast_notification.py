import socket

BROADCAST_ADDRESS = "255.255.255.255"
PORT = 5017

server = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

server.setsockopt(
    socket.SOL_SOCKET,
    socket.SO_BROADCAST,
    1
)

try:
    message = "Network announcement: Server is online!"

    server.sendto(
        message.encode("utf-8"),
        (BROADCAST_ADDRESS, PORT)
    )

    print("Broadcast notification sent!")
    print("Destination:", BROADCAST_ADDRESS)
    print("Port:", PORT)

finally:
    server.close()
