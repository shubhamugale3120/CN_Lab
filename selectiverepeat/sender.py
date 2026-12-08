
import socket
import time

sender = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

receiver_address = ("127.0.0.1", 5002)

window_size = 4
timeout = 3

sender.settimeout(0.2)

frames = [
    "Hello",
    "Computer Networks",
    "Python Programming",
    "Sliding Window",
    "Selective Repeat ARQ",
    "END"
]

base = 0
next_seq = 0

# Store acknowledgement and sending time
acked = set()
sent_time = {}

print("Selective Repeat Sender Started")

while base < len(frames):

    # Send frames within the window
    while next_seq < base + window_size and next_seq < len(frames):

        packet = f"DATA|{next_seq}|{frames[next_seq]}"

        sender.sendto(packet.encode(), receiver_address)

        print("Frame sent:", next_seq)

        sent_time[next_seq] = time.monotonic()

        next_seq += 1

    # Receive individual ACK
    try:

        data, addr = sender.recvfrom(1024)

        message = data.decode()

        packet_type, ack = message.split("|")

        ack = int(ack)

        if packet_type == "ACK" and base <= ack < next_seq:

            if ack not in acked:

                print("ACK received:", ack)

                acked.add(ack)

    except socket.timeout:
        pass

    # Slide sender window
    while base in acked:
        base += 1

    # Check timeout of each unacknowledged frame
    current_time = time.monotonic()

    for i in range(base, next_seq):

        if i not in acked:

            if current_time - sent_time[i] >= timeout:

                print("\nTimeout for Frame:", i)

                packet = f"DATA|{i}|{frames[i]}"

                sender.sendto(packet.encode(), receiver_address)

                print("Retransmitting only Frame:", i)

                sent_time[i] = time.monotonic()

sender.close()

print("\nAll frames transmitted successfully!")
print("Sender closed.")
