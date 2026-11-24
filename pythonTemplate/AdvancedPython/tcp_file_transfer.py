# tcp_file_transfer.py
import socket
from pathlib import Path

HOST = "127.0.0.1"
PORT = 5004

FILE_PATH = Path("sample.txt")

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    client.connect((HOST, PORT))

    with FILE_PATH.open("rb") as file:
        while chunk := file.read(4096):
            client.sendall(chunk)

    # Signal that no more file data will be sent
    client.shutdown(socket.SHUT_WR)

    print("File sent successfully!")

finally:
    client.close()
