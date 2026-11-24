import socket
import json

HOST = "127.0.0.1"
PORT = 5012

MAX_RETRIES = 3
TIMEOUT = 2

client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
client.settimeout(TIMEOUT)

packet = {
    "message_id": 1,
    "message": "Hello UDP server!"
}

data = json.dumps(packet).encode("utf-8")

try:
    for attempt in range(1, MAX_RETRIES + 1):

        print(f"Sending message... Attempt {attempt}")

        client.sendto(data, (HOST, PORT))

        try:
            response, address = client.recvfrom(1024)

            acknowledgement = json.loads(response.decode("utf-8"))

            if (
                acknowledgement.get("message_id") == packet["message_id"]
                and acknowledgement.get("status") == "received"
            ):
                print("Message successfully acknowledged!")
                break

            print("Received an invalid acknowledgement.")

        except socket.timeout:
            print("No acknowledgement received.")

    else:
        print("Maximum retries reached. Message delivery unconfirmed.")

except (UnicodeDecodeError, json.JSONDecodeError):
    print("Invalid response received.")

finally:
    client.close()
