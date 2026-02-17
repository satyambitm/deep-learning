import socket

def arp_client():
    s = socket.socket()
    s.connect(("localhost", 1100))

    ip = input("Enter the IP Address: ")
    s.send(ip.encode())

    print("ARP From Server::")
    while True:
        data = s.recv(1024).decode()
        if not data or data.strip().lower() == "end":
            break
        print(data)

    s.close()

if __name__ == "__main__":
    arp_client()
