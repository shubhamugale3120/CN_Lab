
import socket

sender = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

receiver_address = ("127.0.0.1", 5001)

window_size = 4
timeout = 3

sender.settimeout(timeout)

# Data frames
frames = [
    "Hello",
    "Computer Networks",
    "Python Programming",
    "Sliding Window",
    "Go Back N ARQ",
    "END"
]

base = 0
next_seq = 0

print("Go-Back-N Sender Started")

while base < len(frames):

    # Send frames within window
    while next_seq < base + window_size and next_seq < len(frames):

        packet = f"DATA|{next_seq}|{frames[next_seq]}"

        sender.sendto(packet.encode(), receiver_address)

        print("Frame sent:", next_seq)

        next_seq += 1

    try:

        # Receive cumulative ACK
        data, addr = sender.recvfrom(1024)

        ack_message = data.decode()

        packet_type, ack = ack_message.split("|")

        ack = int(ack)

        if packet_type == "ACK" and base <= ack < next_seq:

            print("ACK received:", ack)

            # Slide sender window
            base = ack + 1

    except socket.timeout:

        print("\nTimeout occurred!")
        print("Retransmitting all unacknowledged frames...")

        # Go-Back-N retransmission
        for i in range(base, next_seq):

            packet = f"DATA|{i}|{frames[i]}"

            sender.sendto(packet.encode(), receiver_address)

            print("Retransmitted frame:", i)

sender.close()

print("\nAll frames transmitted successfully!")
print("Sender closed.")
