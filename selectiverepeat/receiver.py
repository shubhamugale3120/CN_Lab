
import socket

receiver = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

receiver.bind(("0.0.0.0", 5002))

print("Selective Repeat Receiver Started")
print("Waiting for frames...")

window_size = 4
expected_seq = 0
buffer = {}

# Simulate loss of Frame 1 only once
DROP_FRAME_ONCE = True
dropped = False

TOTAL_FRAMES = 6

while expected_seq < TOTAL_FRAMES:

    data, addr = receiver.recvfrom(1024)

    message = data.decode()
    packet_type, seq, payload = message.split("|", 2)

    seq = int(seq)

    # Simulate packet loss
    if DROP_FRAME_ONCE and seq == 1 and not dropped:
        print("Frame 1 intentionally dropped!")
        dropped = True
        continue

    # Check if frame is inside receiver window
    if expected_seq <= seq < expected_seq + window_size:

        if seq not in buffer:
            buffer[seq] = payload
            print("Frame received:", seq)

        # Send individual ACK
        ack = f"ACK|{seq}"
        receiver.sendto(ack.encode(), addr)

        print("ACK sent:", seq)

        # Deliver buffered frames in correct order
        while expected_seq in buffer:

            received_data = buffer.pop(expected_seq)

            print("Delivering Frame:", expected_seq)
            print("Data:", received_data)

            expected_seq += 1

    # Duplicate frame: send ACK again
    elif seq < expected_seq:

        print("Duplicate frame received:", seq)

        ack = f"ACK|{seq}"
        receiver.sendto(ack.encode(), addr)

        print("ACK resent:", seq)

    else:
        print("Frame outside receiver window:", seq)

receiver.close()

print("Receiver closed.")
