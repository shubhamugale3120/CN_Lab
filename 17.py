
import socket

print("===== PACKET ANALYSIS =====")
print("1. Generate TCP Traffic")
print("2. Generate UDP Traffic")

choice = int(input("Enter your choice: "))

if choice == 1:
    # TCP Client
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)

    try:
        client.connect(("example.com", 80))

        request = "GET / HTTP/1.1\r\nHost: example.com\r\nConnection: close\r\n\r\n"
        client.sendall(request.encode())

        response = client.recv(1024)
        print("TCP Response received:")
        print(response[:200].decode(errors="ignore"))

    except Exception as e:
        print("TCP Error:", e)

    finally:
        client.close()

elif choice == 2:
    # UDP Client
    client = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)

    try:
        client.sendto(b"Hello from UDP client", ("8.8.8.8", 53))
        print("UDP packet sent successfully!")

    except Exception as e:
        print("UDP Error:", e)

    finally:
        client.close()

else:
    print("Invalid choice!")
