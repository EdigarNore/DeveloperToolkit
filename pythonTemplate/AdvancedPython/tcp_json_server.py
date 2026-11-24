import socket
import json

HOST = "127.0.0.1"
PORT = 5005


def handle_request(data):
    request = json.loads(data.decode("utf-8"))

    # Process the client's request
    if request.get("action") == "greeting":
        response = {
            "status": "success",
            "message": f"Welcome, {request.get('name', 'Guest')}!"
        }
    else:
        response = {
            "status": "error",
            "message": "Unknown action"
        }

    return json.dumps(response).encode("utf-8")


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

try:
    server.bind((HOST, PORT))
    server.listen()

    print(f"JSON server listening on {HOST}:{PORT}")

    connection, address = server.accept()

    with connection:
        print("Connected to:", address)

        data = connection.recv(4096)

        if data:
            response = handle_request(data)
            connection.sendall(response)

finally:
    server.close()
