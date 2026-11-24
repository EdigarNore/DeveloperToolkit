import socket

HOST = "127.0.0.1"
PORT = 5005

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind((HOST, PORT))

print(f"UDP server listening on {HOST}:{PORT}")

try:
    while True:
        data, client_address = server.recvfrom(1024)

        message = data.decode("utf-8")
        print(f"Client says: {message}")

        response = "Message received!"
        server.sendto(response.encode("utf-8"), client_address)

except KeyboardInterrupt:
    print("\nServer shutting down.")

finally:
    server.close()
