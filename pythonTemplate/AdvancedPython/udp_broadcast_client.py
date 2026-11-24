import socket

BROADCAST_ADDRESS = "255.255.255.255"
PORT = 5006

# Create a UDP socket
client = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

try:
    # Enable broadcast transmission
    client.setsockopt(
        socket.SOL_SOCKET,
        socket.SO_BROADCAST,
        1
    )

    # Prepare a broadcast message
    message = "Hello to all devices on the local network!"

    # Send the broadcast
    client.sendto(
        message.encode("utf-8"),
        (BROADCAST_ADDRESS, PORT)
    )

    print("Broadcast message sent successfully!")

finally:
    client.close()
