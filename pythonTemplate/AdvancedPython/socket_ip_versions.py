import socket

addresses = [
    "127.0.0.1",
    "::1",
    "8.8.8.8",
    "2001:4860:4860::8888"
]

for address in addresses:
    try:
        socket.inet_pton(socket.AF_INET, address)
        print(f"{address} is a valid IPv4 address.")

    except OSError:
        try:
            socket.inet_pton(socket.AF_INET6, address)
            print(f"{address} is a valid IPv6 address.")

        except OSError:
            print(f"{address} is not a valid IP address.")
