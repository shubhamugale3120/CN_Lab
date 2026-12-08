
import socket

def decode_hamming(code):
    b = [0] + [int(x) for x in code]

    # Calculate syndrome
    s1 = b[1] ^ b[3] ^ b[5] ^ b[7]
    s2 = b[2] ^ b[3] ^ b[6] ^ b[7]
    s4 = b[4] ^ b[5] ^ b[6] ^ b[7]

    error_position = s1 + (s2 * 2) + (s4 * 4)

    # Detect and correct error
    if error_position != 0:
        print("Error detected at position:", error_position)
        b[error_position] ^= 1
        print("Error corrected!")

    # Extract data bits
    return str(b[3]) + str(b[5]) + str(b[6]) + str(b[7])


# Create TCP server
server = socket.socket(socket.AF_INET, socket.SOCK_STREAM) #use for IPv4 and TCP AF_INET is use for IPv4 and SOCK_STREAM is for TCP

server.bind(("127.0.0.1", 5006))
server.listen(1)

print("Receiver waiting for sender...")

conn, addr = server.accept() #conn is the socket object for the connection, and addr is the address of the sender
print("Connected to sender:", addr)

data = b"" # why b is used here is because we are receiving bytes from the socket, and we want to store it in a bytes object. The b prefix indicates that the string is a bytes literal.

while True:
    chunk = conn.recv(4096) #here 4096 is the buffer size, which means that the receiver will read up to 4096 bytes of data from the socket at a time. The recv() method returns a bytes object containing the received data. If no data is received, it returns an empty bytes object.

    if not chunk:
        break

    data += chunk

# Convert received data into codewords
encoded = data.decode().strip().split() #decode is used to convert the bytes object into a string, and strip() is used to remove any leading or trailing whitespace characters. The split() method is then used to split the string into a list of codewords based on whitespace.

decoded_bits = ""

print("\nReceived Hamming Code:")

for code in encoded:
    print(code)
    decoded_bits += decode_hamming(code)

# Convert 8-bit binary into ASCII characters
message = ""

for i in range(0, len(decoded_bits), 8): #the range() function generates a sequence of numbers starting from 0 up to the length of decoded_bits, with a step size of 8. This means that the loop will iterate over every 8 bits in the decoded_bits string.
    byte = decoded_bits[i:i+8]

    if len(byte) == 8:
        message += chr(int(byte, 2))

print("\nOriginal Message:", message)

conn.close()
server.close()

print("Connection closed.")
