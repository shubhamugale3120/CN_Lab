import socket

# Create TCP socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind IP and port
server.bind(("0.0.0.0", 12345))

# Listen for clients
server.listen(1)

print("Server is waiting for connection...")

# Accept client
conn, addr = server.accept()

print("Connected with:", addr)

# Receive message
data = conn.recv(1024).decode()
print("Client:", data)

# Send response
conn.send("Hello from Server!".encode())

# Close connection
conn.close()
server.close()