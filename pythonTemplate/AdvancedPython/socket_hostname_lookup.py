import socket

ip_addresses = [
    "8.8.8.8",
    "1.1.1.1",
    "127.0.0.1"
]

for ip_address in ip_addresses:
    print(f"\nLooking up IP: {ip_address}")

    try:
        # Perform reverse DNS lookup
        hostname, aliases, addresses = socket.gethostbyaddr(
            ip_address
        )

        print("Hostname:", hostname)
        print("Aliases:", aliases)
        print("IP Addresses:", addresses)

    except socket.herror:
        print("No hostname found for this IP address.")

    except socket.gaierror:
        print("Address lookup failed.")
