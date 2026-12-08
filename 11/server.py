
import socket
import math

server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

server.bind(("0.0.0.0", 5003))
server.listen(1)

print("Calculator Server Started...")
print("Waiting for client...")

conn, addr = server.accept()

print("Connected with:", addr)

while True:

    # Receive request
    data = b""

    while not data.endswith(b"\n"):
        chunk = conn.recv(1024)

        if not chunk:
            break

        data += chunk

    if not data:
        break

    request = data.decode().strip()

    if request == "EXIT":
        break

    parts = request.split()

    operation = parts[0]

    try:

        if operation in ["+", "-", "*", "/"]:

            a = float(parts[1])
            b = float(parts[2])

            if operation == "+":
                result = a + b

            elif operation == "-":
                result = a - b

            elif operation == "*":
                result = a * b

            elif operation == "/":
                if b == 0:
                    raise ValueError("Division by zero")
                result = a / b

        elif operation in ["sin", "cos", "tan"]:

            angle = float(parts[1])

            radians = math.radians(angle)

            if operation == "sin":
                result = math.sin(radians)

            elif operation == "cos":
                result = math.cos(radians)

            elif operation == "tan":
                if math.isclose(math.cos(radians), 0, abs_tol=1e-12):
                    raise ValueError("Tangent is undefined")
                result = math.tan(radians)

        else:
            raise ValueError("Invalid operation")

        response = str(result)

    except (ValueError, IndexError):
        response = "Error: Invalid input or calculation"

    conn.sendall((response + "\n").encode())

    print("Request:", request)
    print("Result:", response)

conn.close()
server.close()

print("Server closed.")
