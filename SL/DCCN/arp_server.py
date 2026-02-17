import socket
import subprocess

def arp_server():
    s= socket.socket()
    s.bind(("localhost", 1100))
    s.listen(1)
    print("ARP server running...")
    conn, addr = s.accept()
    print("Client connected:", addr)

    ip = conn.recv(1024).decode()
    print("Received IP:", ip)

    try:
        result = subprocess.check_output(f"arp -a {ip}", shell=True, text=True)
        for line in result.splitlines():
            conn.send((line + "\n").encode())
    except Exception as e:
        conn.send(f"Error: {e}\n".encode())

    conn.send("end".encode())
    conn.close()
    s.close()

if __name__ == "__main__":
    arp_server()
