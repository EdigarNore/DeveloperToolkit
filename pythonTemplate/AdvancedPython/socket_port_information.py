import socket

services = {
    "HTTP": 80,
    "HTTPS": 443,
    "FTP": 21,
    "SSH": 22,
    "DNS": 53,
    "MySQL": 3306
}

print("Common Network Ports")
print("--------------------")

for service, port in services.items():
    try:
        service_name = socket.getservbyport(port)
        print(f"{service}: Port {port} ({service_name})")

    except OSError:
        print(f"{service}: Port {port}")
