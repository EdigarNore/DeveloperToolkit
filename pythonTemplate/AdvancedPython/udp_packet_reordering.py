import json

# Simulated packets arriving out of order
received_packets = [
    {"packet_number": 3, "data": "World!"},
    {"packet_number": 1, "data": "Hello "},
    {"packet_number": 2, "data": "Python "}
]

print("Packets received:")

for packet in received_packets:
    print(f"Packet {packet['packet_number']}: {packet['data']}")

# Store packets by their sequence number
ordered_packets = {}

for packet in received_packets:
    number = packet["packet_number"]
    ordered_packets[number] = packet["data"]

# Reassemble packets in the correct order
reassembled_message = "".join(
    ordered_packets[number]
    for number in sorted(ordered_packets)
)

print("\nReassembled message:")
print(reassembled_message)
