
import socket
from pathlib import Path

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("0.0.0.0", 5001))
server.listen(1)

print("Server waiting for connection...")

conn, addr = server.accept()

print("Connected with:", addr)

# Receive file data
destination = Path(__file__).with_name("received_index.txt")
with destination.open("wb") as file:

    while True:
        data = conn.recv(1024)

        if not data:
            break

        file.write(data)

print("File received successfully!")

conn.sendall("File received successfully!".encode())

conn.close()
server.close()
