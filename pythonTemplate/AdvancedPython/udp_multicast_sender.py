import socket

MULTICAST_GROUP = "239.1.1.1"
PORT = 5008

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Set the multicast time-to-live
client.setsockopt(
    socket.IPPROTO_IP,
    socket.IP_MULTICAST_TTL,
    1
)

try:
    message = "Hello multicast group!"

    client.sendto(
        message.encode("utf-8"),
        (MULTICAST_GROUP, PORT)
    )

    print("Multicast message sent!")

finally:
    client.close()
