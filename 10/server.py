
import socket

# Create TCP socket
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Bind IP and port
server.bind(("0.0.0.0", 5000))

# Listen for connection
server.listen(1)

print("Server waiting for connection...")

# Accept client
conn, addr = server.accept()

print("Connected with:", addr)

# Receive message from client
message = conn.recv(1024).decode()
print("Client:", message)

# Send reply
reply = input("Enter your reply: ")
conn.sendall(reply.encode())

print("Message sent!")

conn.close()
server.close()
