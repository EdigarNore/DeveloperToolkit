import socket

HOST = "127.0.0.1"
PORT = 5006

server = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
server.bind((HOST, PORT))

print(f"UDP server listening on port {PORT}")

try:
    while True:
        data, address = server.recvfrom(1024)

        print("\nPacket received!")
        print("Sender:", address)
        print("Packet size:", len(data), "bytes")
        print("Message:", data.decode("utf-8", errors="replace"))

except KeyboardInterrupt:
    print("\nServer shutting down.")

finally:
    server.close()
