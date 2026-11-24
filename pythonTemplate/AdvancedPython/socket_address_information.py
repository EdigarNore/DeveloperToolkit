import socket

hostname = socket.gethostname()

print("NETWORK INFORMATION")
print("-------------------")

# Get the computer's hostname
print("Hostname:", hostname)

# Get the computer's IP address
try:
    ip_address = socket.gethostbyname(hostname)
    print("IP Address:", ip_address)

except socket.gaierror:
    print("Could not resolve hostname.")


# Resolve a domain name
domain = "example.com"

try:
    domain_ip = socket.gethostbyname(domain)
    print(f"\nIP address of {domain}: {domain_ip}")

except socket.gaierror:
    print("Could not resolve domain.")


# Retrieve service information
service = socket.getservbyname("http", "tcp")

print("\nHTTP TCP port:", service)
