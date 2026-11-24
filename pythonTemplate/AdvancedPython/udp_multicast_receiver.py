import socket
import struct

MULTICAST_GROUP = "239.1.1.1"
PORT = 5008

receiver = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Allow multiple sockets to use the same port
receiver.setsockopt(
    socket.SOL_SOCKET,
    socket.SO_REUSEADDR,
    1
)

receiver.bind(("", PORT))

# Join the multicast group
group_membership = struct.pack(
    "4s4s",
    socket.inet_aton(MULTICAST_GROUP),
    socket.inet_aton("0.0.0.0")
)

receiver.setsockopt(
    socket.IPPROTO_IP,
    socket.IP_ADD_MEMBERSHIP,
    group_membership
)

print(f"Listening for multicast messages on port {PORT}")

try:
    while True:
        data, sender_address = receiver.recvfrom(1024)

        message = data.decode("utf-8", errors="replace")

        print("Sender:", sender_address)
        print("Message:", message)

except KeyboardInterrupt:
    print("\nReceiver shutting down.")

finally:
    receiver.setsockopt(
        socket.IPPROTO_IP,
        socket.IP_DROP_MEMBERSHIP,
        group_membership
    )
    receiver.close()
