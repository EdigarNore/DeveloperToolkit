import socket

BROADCAST_ADDRESS = "255.255.255.255"
PORT = 5007

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Enable UDP broadcasting
client.setsockopt(
    socket.SOL_SOCKET,
    socket.SO_BROADCAST,
    1
)

try:
    message = "Hello devices on the local network!"

    client.sendto(
        message.encode("utf-8"),
        (BROADCAST_ADDRESS, PORT)
    )

    print("Broadcast message sent!")

finally:
    client.close()
