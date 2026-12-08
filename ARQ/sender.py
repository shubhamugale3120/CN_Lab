
import socket

sender = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

# Receiver IP and port
receiver_address = ("127.0.0.1", 5000)

seq = 0
timeout = 3

sender.settimeout(timeout)

print("One Bit ARQ Sender Started")

while True:

    message = input("\nEnter message (EXIT to stop): ")

    packet = f"DATA|{seq}|{message}".encode()

    while True:

        # Send data packet
        sender.sendto(packet, receiver_address)

        print("Frame sent:", seq)

        try:
            # Wait for ACK
            ack, addr = sender.recvfrom(1024)

            ack_message = ack.decode()
            packet_type, ack_seq = ack_message.split("|")

            ack_seq = int(ack_seq)

            if packet_type == "ACK" and ack_seq == seq:

                print("ACK received:", ack_seq)
                print("Frame successfully transmitted!")

                break

        except socket.timeout:
            print("ACK not received!")
            print("Retransmitting frame:", seq)

    # Toggle sequence number
    seq = 1 - seq

    if message == "EXIT":
        break

sender.close()
print("Sender closed.")
