
import socket
from pathlib import Path

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("127.0.0.1", 5004))

print("Connected to Media Server!")

print("\n===== MEDIA FILE TRANSFER =====")
print("1. Audio File Transfer")
print("2. Video File Transfer")

choice = input("Enter your choice: ")

if choice == "1":
    filename = "audio.mp3"

elif choice == "2":
    filename = "video.mp4"

else:
    print("Invalid choice!")
    client.close()
    raise SystemExit

# Find file in the same folder
source = Path(__file__).with_name(filename)

if not source.is_file():
    print("File not found:", filename)
    client.close()
    raise SystemExit

file_size = source.stat().st_size

# Send filename and file size
header = f"{filename}|{file_size}\n"
client.sendall(header.encode())

print("Sending:", filename)

# Send file data
with source.open("rb") as file:

    while True:

        data = file.read(4096)

        if not data:
            break

        client.sendall(data)

# Inform server that sending is complete
client.shutdown(socket.SHUT_WR)

print("File sent successfully!")

# Receive confirmation
reply = client.recv(1024).decode()

print("Server:", reply)

client.close()
