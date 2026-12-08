
import socket
import threading

# Use 127.0.0.1 for same laptop.
# For another laptop, enter the server's IPv4 address.
HOST = input("Enter server IP address: ")
PORT = 5000

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
client.connect((HOST, PORT))

print("Connected to chat server!")
print("Type exit to leave the chat.")

def receive_messages():
    reader = client.makefile("r", encoding="utf-8")

    try:
        for message in reader:
            print("\n" + message.strip())
    except:
        pass

    print("\nDisconnected from server.")

thread = threading.Thread(target=receive_messages)
thread.daemon = True
thread.start()

try:
    while True:
        message = input()

        client.sendall((message + "\n").encode())

        if message.lower() == "exit":
            break

except:
    print("Connection closed.")

finally:
    client.close()
