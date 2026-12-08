
import socket

# Create TCP socket
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

# Connect to server
client.connect(("127.0.0.1", 5000))

print("Connected to server!")

# Send message
message = input("Enter your message: ")
client.sendall(message.encode())

# Receive reply
reply = client.recv(1024).decode()
print("Server:", reply)

client.close()
