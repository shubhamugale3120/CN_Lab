
import socket

print("===== DNS LOOKUP =====")
print("1. URL to IP Address")
print("2. IP Address to Hostname")

choice = int(input("Enter your choice: "))

if choice == 1:
    url = input("Enter domain name (e.g. google.com): ")

    try:
        ip = socket.gethostbyname(url)
        print("IP Address:", ip)

    except socket.gaierror:
        print("Unable to find IP address!")

elif choice == 2:
    ip = input("Enter IP address (e.g. 8.8.8.8): ")

    try:
        hostname = socket.gethostbyaddr(ip)
        print("Hostname:", hostname[0])

    except socket.herror:
        print("Unable to find hostname!")

else:
    print("Invalid choice!")
