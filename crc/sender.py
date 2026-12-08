
import socket

def calculate_crc(data, generator):
    bits = list(map(int, data + "0" * (len(generator) - 1)))
    gen = list(map(int, generator))

    for i in range(len(data)):
        if bits[i] == 1:
            for j in range(len(gen)):
                bits[i + j] ^= gen[j]

    remainder = ''.join(map(str, bits[-(len(generator) - 1):]))
    return data + remainder


data = input("Enter binary data: ")
generator = "1101"

if not data or any(bit not in "01" for bit in data):
    print("Please enter valid binary data only!")
    exit()

codeword = calculate_crc(data, generator)

print("\nGenerator:", generator)
print("CRC Codeword:", codeword)

choice = input("Introduce an error? (y/n): ")

if choice.lower() == "y":
    bits = list(codeword)

    # Flip one bit
    bits[0] = "1" if bits[0] == "0" else "0"

    codeword = ''.join(bits)
    print("Error introduced!")

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    client.connect(("127.0.0.1", 5007))
    client.sendall(codeword.encode())
    client.shutdown(socket.SHUT_WR)

    print("Data sent successfully!")

except Exception as e:
    print("Connection error:", e)

finally:
    client.close()
