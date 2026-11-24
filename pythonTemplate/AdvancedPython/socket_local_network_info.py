import socket

try:
    hostname = socket.gethostname()

    print("Computer hostname:", hostname)

    addresses = socket.getaddrinfo(
        hostname,
        None,
        socket.AF_UNSPEC,
        socket.SOCK_STREAM
    )

    print("\nLocal IP addresses:")
    print("-------------------")

    seen_addresses = set()

    for result in addresses:
        address = result[4][0]

        if address not in seen_addresses:
            seen_addresses.add(address)
            print(address)

except socket.gaierror as error:
    print("Could not retrieve network information:", error)
