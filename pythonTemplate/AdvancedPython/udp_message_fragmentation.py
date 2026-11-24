import json
import math

MAX_CHUNK_SIZE = 10

message = "Python networking makes communication possible!"

# Split the message into smaller chunks
chunks = [
    message[i:i + MAX_CHUNK_SIZE]
    for i in range(0, len(message), MAX_CHUNK_SIZE)
]

total_chunks = len(chunks)

print("Original message:", message)
print("Total packets:", total_chunks)

# Add packet information
packets = []

for index, chunk in enumerate(chunks):
    packet = {
        "packet_number": index + 1,
        "total_packets": total_chunks,
        "data": chunk
    }

    packets.append(json.dumps(packet))

# Reassemble the message
received_chunks = {}

for packet_data in packets:
    packet = json.loads(packet_data)

    packet_number = packet["packet_number"]
    received_chunks[packet_number] = packet["data"]

reassembled_message = "".join(
    received_chunks[number]
    for number in range(1, total_chunks + 1)
)

print("\nReassembled message:", reassembled_message)
