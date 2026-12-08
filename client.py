import socket

# Create TCP socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to server
client.connect(("127.0.0.1", 12345))

# Send message
client.send("Hello from Client!".encode())

# Receive response
data = client.recv(1024).decode()

print("Server:", data)

# Close connection
client.close()