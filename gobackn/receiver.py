
import socket

receiver = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

receiver.bind(("0.0.0.0", 5001))

print("Go-Back-N Receiver Started")
print("Waiting for frames...")

expected_seq = 0

# Change to True to simulate loss of the first frame
DROP_FIRST_FRAME = False
dropped_once = False

while True:

    data, addr = receiver.recvfrom(1024)

    message = data.decode()
    packet_type, seq, payload = message.split("|", 2)

    seq = int(seq)

    # Simulate packet loss for testing
    if DROP_FIRST_FRAME and not dropped_once and seq == 0:
        print("Frame 0 intentionally dropped!")
        dropped_once = True
        continue

    if seq == expected_seq:

        print("Frame received:", seq)

        if payload == "END":
            ack = f"ACK|{seq}"  #f is used for string formatting, it allows you to embed the value of seq directly into the string. The resulting string will be in the format "ACK|<seq>", where <seq> is replaced by the actual sequence number of the received frame.
            receiver.sendto(ack.encode(), addr)
            print("ACK sent:", seq)
            break

        print("Data:", payload)

        expected_seq += 1

    else:

        print("Out of order frame discarded:", seq)

    # Send cumulative ACK
    ack = f"ACK|{expected_seq - 1}"

    receiver.sendto(ack.encode(), addr)

    print("Cumulative ACK sent:", expected_seq - 1)

receiver.close()

print("Receiver closed.")
