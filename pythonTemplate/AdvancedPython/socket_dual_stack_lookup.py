import socket

hostname = "google.com"

try:
    results = socket.getaddrinfo(
        hostname,
        None,
        socket.AF_UNSPEC,
        socket.SOCK_STREAM
    )

    print(f"IP addresses for {hostname}")
    print("-----------------------------")

    seen_addresses = set()

    for result in results:
        family = result[0]
        address = result[4][0]

        if address in seen_addresses:
            continue

        seen_addresses.add(address)

        if family == socket.AF_INET:
            print(f"IPv4: {address}")

        elif family == socket.AF_INET6:
            print(f"IPv6: {address}")

except socket.gaierror as error:
    print("DNS lookup failed:", error)
