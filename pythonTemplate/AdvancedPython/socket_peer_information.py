import socket

host = "example.com"
port = 80

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.settimeout(5)

try:
    client.connect((host, port))

    print("Connection established!")

    # Get the local address and port
    local_address = client.getsockname()

    # Get the remote server address and port
    remote_address = client.getpeername()

    print("\nLocal connection information:")
    print("IP Address:", local_address[0])
    print("Port:", local_address[1])

    print("\nRemote server information:")
    print("IP Address:", remote_address[0])
    print("Port:", remote_address[1])

except socket.error as error:
    print("Connection failed:", error)

finally:
    client.close()
