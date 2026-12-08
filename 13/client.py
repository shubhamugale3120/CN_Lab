
import socket
import struct
from pathlib import Path

sender = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Receiver IP address
receiver_address = ("127.0.0.1", 5005)

sender.settimeout(2)

print("UDP File Sender Started")

print("\n===== FILE TRANSFER =====")
print("1. Script File")
print("2. Text File")
print("3. Audio File")
print("4. Video File")

choice = input("Enter choice: ")

files = {
    "1": "sample.py",
    "2": "index.txt",
    "3": "audio.mp3",
    "4": "video.mp4"
}

if choice not in files:
    print("Invalid choice!")
    sender.close()
    raise SystemExit

filename = files[choice]

source = Path(__file__).with_name(filename)

if not source.is_file():
    print("File not found:", filename)
    sender.close()
    raise SystemExit

file_size = source.stat().st_size

# Send file header
name = filename.encode()

header = (
    b"H"
    + struct.pack("!H", len(name))
    + name
    + struct.pack("!Q", file_size)
)

sender.sendto(header, receiver_address)

# Wait for header acknowledgement
try:
    ack, addr = sender.recvfrom(1024)

    if ack != b"H":
        raise ConnectionError("Invalid header ACK")

except socket.timeout:
    print("Receiver not responding!")
    sender.close()
    raise SystemExit

print("Sending:", filename)

seq = 0
chunk_size = 1000

with source.open("rb") as file:

    while True:

        chunk = file.read(chunk_size)

        if not chunk:
            break

        packet = b"D" + struct.pack("!I", seq) + chunk

        # Stop-and-Wait retransmission
        while True:

            sender.sendto(packet, receiver_address)

            try:
                ack, addr = sender.recvfrom(1024)

                if addr == receiver_address and ack == (
                    b"A" + struct.pack("!I", seq)
                ):
                    print("ACK received:", seq)
                    break

            except socket.timeout:
                print("Timeout! Resending packet:", seq)

        seq += 1

# Wait for final confirmation
try:
    final_ack, addr = sender.recvfrom(1024)

    if final_ack == b"F":
        print("\nFile transferred successfully!")

except socket.timeout:
    print("Final confirmation not received.")

sender.close()
print("Sender closed.")
