
import socket
import threading

HOST = "0.0.0.0"
PORT = 5000

clients = []
lock = threading.Lock()

def broadcast(message, sender):
    with lock:
        for client in clients[:]:
            if client != sender:
                try:
                    client.sendall(message)
                except:
                    clients.remove(client)
                    client.close()

def handle_client(client, address):
    print("Connected:", address)

    try:
        reader = client.makefile("r", encoding="utf-8")

        for message in reader:
            message = message.rstrip("\n")

            if message.lower() == "exit":
                break

            print(address, ":", message)

            broadcast(
                (str(address) + ": " + message + "\n").encode(),
                client
            )

    except Exception as e:
        print("Client error:", e)

    finally:
        with lock:
            if client in clients:
                clients.remove(client)

        client.close()
        print("Disconnected:", address)

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)

server.bind((HOST, PORT))
server.listen()

print("TCP Chat Server started...")
print("Waiting for clients...")

while True:
    client, address = server.accept()

    with lock:
        clients.append(client)

    thread = threading.Thread(
        target=handle_client,
        args=(client, address)
    )
    thread.start()
