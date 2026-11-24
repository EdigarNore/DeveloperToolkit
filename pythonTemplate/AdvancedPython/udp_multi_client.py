import socket

HOST = "127.0.0.1"
PORT = 5016

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
client.settimeout(5)

try:
    message = input("Enter a message for the server: ")

    client.sendto(
        message.encode("utf-8"),
        (HOST, PORT)
    )

    print("Message sent!")

    data, server_address = client.recvfrom(1024)

    response = data.decode("utf-8")

    print("\nServer response:", response)
    print("Server address:", server_address)

except socket.timeout:
    print("Server did not respond.")

finally:
    client.close()
