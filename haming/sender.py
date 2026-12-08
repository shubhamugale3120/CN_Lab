
import socket

def encode_hamming(data):
    d1, d2, d3, d4 = [int(x) for x in data]

    # Calculate parity bits (even parity)
    p1 = d1 ^ d2 ^ d4 #why this data is used here is because we are calculating the parity bits for the Hamming code. The parity bits are calculated based on the data bits (d1, d2, d3, d4) using XOR operations. The parity bits are placed at specific positions in the 7-bit Hamming code to ensure that the overall code has even parity. The calculations for p1, p2, and p4 are as follows:
    p2 = d1 ^ d3 ^ d4  #but 
    p4 = d2 ^ d3 ^ d4

    # Return 7-bit Hamming code
    return (
        str(p1) + str(p2) + str(d1) +
        str(p4) + str(d2) + str(d3) + str(d4)
    )


message = input("Enter a message: ")

# Check ASCII range
if any(ord(ch) > 255 for ch in message):
    print("Please enter ASCII characters only.")
    exit()

encoded_data = []

# Convert each character into 8-bit ASCII
for char in message:
    binary = format(ord(char), "08b")

    # Divide into two 4-bit groups
    first = encode_hamming(binary[:4])
    second = encode_hamming(binary[4:])

    encoded_data.append(first)
    encoded_data.append(second)

print("\nEncoded Hamming Data:")
print(" ".join(encoded_data))

# Introduce an error for demonstration
choice = input("\nInject an error? (y/n): ")

if choice.lower() == "y" and encoded_data:
    code = list(encoded_data[0])

    # Flip the third bit
    code[2] = "1" if code[2] == "0" else "0"

    encoded_data[0] = "".join(code)

    print("Single-bit error introduced!")

# Connect to receiver on same computer
client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

try:
    client.connect(("127.0.0.1", 5006))

    transmission = " ".join(encoded_data)

    client.sendall(transmission.encode())

    # Signal end of transmission
    client.shutdown(socket.SHUT_WR)

    print("\nData sent successfully!")

except Exception as e:
    print("Error:", e)

finally:
    client.close()
