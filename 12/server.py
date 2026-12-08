
import socket
from pathlib import Path

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("0.0.0.0", 5004))
server.listen(1)

print("Media Server Waiting for Connection...")

conn, addr = server.accept()

print("Connected with:", addr)

# Receive filename and file size
header = b""

while not header.endswith(b"\n"):
    data = conn.recv(1)

    if not data:
        raise ConnectionError("Header not received")

    header += data

filename, size = header.decode().strip().split("|")

file_size = int(size)

# Save file in the same folder
destination = Path(__file__).with_name("received_" + Path(filename).name)

received = 0

with destination.open("wb") as file:

    while received < file_size:

        data = conn.recv(min(4096, file_size - received))

        if not data:
            raise ConnectionError("File transfer interrupted")

        file.write(data)
        received += len(data)

print("File received:", destination.name)
print("File size:", received, "bytes")

conn.sendall(b"File received successfully!")

conn.close()
server.close()

print("Server closed.")
