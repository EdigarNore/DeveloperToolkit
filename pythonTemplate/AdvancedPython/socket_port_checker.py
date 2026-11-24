import socket

host = "example.com"
ports = [80, 443, 22, 3306]

print(f"Checking ports on {host}")
print("--------------------------")

for port in ports:
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.settimeout(3)

    try:
        result = client.connect_ex((host, port))

        if result == 0:
            print(f"Port {port}: OPEN")
        else:
            print(f"Port {port}: CLOSED or FILTERED")

    except socket.error as error:
        print(f"Port {port}: Error - {error}")

    finally:
        client.close()
