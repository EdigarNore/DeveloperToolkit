import socket

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Allow the address to be reused quickly
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

# Set a timeout for socket operations
server.settimeout(5)

# Read the current timeout
print("Socket timeout:", server.gettimeout())

# Check whether address reuse is enabled
reuse_address = server.getsockopt(
    socket.SOL_SOCKET,
    socket.SO_REUSEADDR
)

print("Address reuse enabled:", bool(reuse_address))

server.close()
