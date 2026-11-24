import socket

HOST = "0.0.0.0"
PORT = 5017

receiver = socket.socket(
    socket.AF_INET,
    socket.SOCK_DGRAM
)

receiver.setsockopt(
    socket.SOL_SOCKET,
    socket.SO_REUSEADDR,
    1
)

receiver.bind((HOST, PORT))

print(f"Listening for broadcast notifications on port {PORT}")

try:
    while True:
        data, sender_address = receiver.recvfrom(1024)

        message = data.decode("utf-8", errors="replace")

        print("\nBroadcast notification received!")
        print("Sender:", sender_address)
        print("Message:", message)

except KeyboardInterrupt:
    print("\nReceiver shutting down.")

finally:
    receiver.close()
