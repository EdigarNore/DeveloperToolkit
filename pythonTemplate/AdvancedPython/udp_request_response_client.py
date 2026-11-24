import socket

HOST = "127.0.0.1"
PORT = 5005

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
client.settimeout(5)

try:
    message = "Hello UDP server!"

    client.sendto(message.encode("utf-8"), (HOST, PORT))

    print("Message sent:", message)

    data, server_address = client.recvfrom(1024)

    response = data.decode("utf-8")

    print("Server response:", response)
    print("Server address:", server_address)

except socket.timeout:
    print("No response received from the server.")

finally:
    client.close()
