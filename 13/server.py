
import socket
import struct
from pathlib import Path

receiver = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

receiver.bind(("0.0.0.0", 5005))

print("UDP File Receiver Started...")
print("Waiting for file...")

receiver.settimeout(10)

# Receive file header
data, addr = receiver.recvfrom(2048)

if data[0:1] != b"H":
    raise ValueError("Invalid file header")

name_length = struct.unpack("!H", data[1:3])[0]

filename = data[3:3 + name_length].decode()

file_size = struct.unpack("!Q", data[3 + name_length:11 + name_length])[0]

# Save file in same folder
destination = Path(__file__).with_name("received_" + Path(filename).name)

print("Receiving:", filename)
print("File size:", file_size, "bytes")

# Acknowledge header
receiver.sendto(b"H", addr)

received = 0
expected_seq = 0

with destination.open("wb") as file:

    while received < file_size:

        packet, sender_addr = receiver.recvfrom(2048)

        if sender_addr != addr:
            continue

        if packet[0:1] != b"D":
            continue

        seq = struct.unpack("!I", packet[1:5])[0]
        chunk = packet[5:]

        if seq == expected_seq:

            file.write(chunk)
            received += len(chunk)

            print("Received packet:", seq)

            receiver.sendto(
                b"A" + struct.pack("!I", seq), addr
            )

            expected_seq += 1

        elif seq < expected_seq:

            # Duplicate packet: send ACK again
            receiver.sendto(
                b"A" + struct.pack("!I", seq), addr
            )

# Send final confirmation
receiver.sendto(b"F", addr)

print("\nFile received successfully!")
print("Saved as:", destination.name)

receiver.close()
