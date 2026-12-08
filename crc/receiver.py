
import socket

def crc_check(data, generator):
    bits = list(map(int, data))
    gen = list(map(int, generator))
    n = len(gen)

    for i in range(len(bits) - n + 1):
        if bits[i] == 1:
            for j in range(n):
                bits[i + j] ^= gen[j]

    remainder = ''.join(map(str, bits[-(n - 1):]))
    return remainder


server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.bind(("127.0.0.1", 5007))
server.listen(1)

print("CRC Receiver waiting for sender...")

conn, addr = server.accept()
print("Connected to sender:", addr)

data = b""

while True:
    chunk = conn.recv(1024)
    if not chunk:
        break
    data += chunk

received = data.decode().strip()

generator = "1101"

print("\nReceived Codeword:", received)

remainder = crc_check(received, generator)

print("CRC Remainder:", remainder)

if all(bit == '0' for bit in remainder):
    print("No error detected!")
else:
    print("Error detected in received data!")
    print("Please retransmit the data.")

conn.close()
server.close()
