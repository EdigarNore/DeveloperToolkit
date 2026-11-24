import socket

HOST = "127.0.0.1"
PORT = 5019

client = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

client.settimeout(3)

try:
    message = "Testing UDP communication"

    client.sendto(
        message.encode("utf-8"),
        (HOST, PORT)
    )

    print("Message sent successfully.")

    data, address = client.recvfrom(1024)

    print("Server response:", data.decode("utf-8"))

except socket.timeout:
    print("Error: The server did not respond in time.")

except ConnectionRefusedError:
    print("Error: The connection was refused.")

except OSError as error:
    print("Network error:", error)

finally:
    client.close()
    print("Socket closed.")
