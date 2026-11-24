import socket

domains = [
    "google.com",
    "github.com",
    "python.org",
    "openai.com"
]

for domain in domains:
    print(f"\nLooking up: {domain}")

    try:
        # Retrieve all available address information
        results = socket.getaddrinfo(
            domain,
            None,
            family=socket.AF_INET,
            type=socket.SOCK_STREAM
        )

        # Extract unique IPv4 addresses
        addresses = sorted({
            result[4][0]
            for result in results
        })

        for address in addresses:
            print("IP Address:", address)

    except socket.gaierror:
        print("Could not resolve domain.")
