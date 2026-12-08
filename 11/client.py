
import socket

client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

client.connect(("127.0.0.1", 5003))

print("Connected to Calculator Server!")

while True:

    print("\n===== CALCULATOR =====")
    print("1. Arithmetic Calculator")
    print("2. Trigonometry Calculator")
    print("3. Exit")

    choice = input("Enter choice: ")

    if choice == "1":

        print("\n1. Addition")
        print("2. Subtraction")
        print("3. Multiplication")
        print("4. Division")

        op = input("Select operation: ")

        operations = {
            "1": "+",
            "2": "-",
            "3": "*",
            "4": "/"
        }

        if op not in operations:
            print("Invalid operation!")
            continue

        a = input("Enter first number: ")
        b = input("Enter second number: ")

        request = f"{operations[op]} {a} {b}"

    elif choice == "2":

        print("\n1. Sine")
        print("2. Cosine")
        print("3. Tangent")

        op = input("Select operation: ")

        operations = {
            "1": "sin",
            "2": "cos",
            "3": "tan"
        }

        if op not in operations:
            print("Invalid operation!")
            continue

        angle = input("Enter angle in degrees: ")

        request = f"{operations[op]} {angle}"

    elif choice == "3":

        client.sendall(b"EXIT\n")
        break

    else:
        print("Invalid choice!")
        continue

    # Send request to server
    client.sendall((request + "\n").encode())

    # Receive result
    data = b""

    while not data.endswith(b"\n"):
        chunk = client.recv(1024)

        if not chunk:
            break

        data += chunk

    if not data:
        print("Server disconnected!")
        break

    print("Result:", data.decode().strip())

client.close()

print("Client disconnected.")
