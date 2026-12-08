
import socket
from pathlib import Path

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("127.0.0.1", 5001))

print("Connected to server!")

# Open index.txt
source = Path(__file__).with_name("index.txt")
with source.open("rb") as file:

    while True:
        data = file.read(1024)

        if not data:
            break

        client.sendall(data)

client.shutdown(socket.SHUT_WR)
print("File sent successfully!")

# Receive confirmation
reply = client.recv(1024).decode()

print("Server:", reply)

client.close()
