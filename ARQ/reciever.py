
import socket

receiver = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

receiver.bind(("0.0.0.0", 5000))

print("Receiver is waiting for packets...")

expected_seq = 0

while True:
    data, addr = receiver.recvfrom(1024)

    message = data.decode()
    packet_type, seq, *payload = message.split("|", 2)

    seq = int(seq)

    if packet_type == "DATA":

        if seq == expected_seq:
            text = payload[0] if payload else ""

            print("Received Frame:", seq)
            print("Data:", text)

            expected_seq = 1 - expected_seq

        else:
            print("Duplicate Frame:", seq)



        # Send acknowledgement
        ack = f"ACK|{seq}"
        receiver.sendto(ack.encode(), addr)

        print("ACK sent:", seq)

        if payload and payload[0] == "EXIT":
            break

receiver.close()
print("Receiver closed.")
