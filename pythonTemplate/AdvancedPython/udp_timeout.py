import socket

HOST = "127.0.0.1"
PORT = 5009

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Wait a maximum of 5 seconds for a response
client.settimeout(5)

try:
    message = "Hello UDP server!"

    client.sendto(
        message.encode("utf-8"),
        (HOST, PORT)
    )

    print("Waiting for server response...")

    data, address = client.recvfrom(1024)

    print("Server response:", data.decode("utf-8"))

except socket.timeout:
    print("Request timed out. No response received.")

finally:
    client.close()
