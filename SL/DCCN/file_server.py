import socket

def send_file(filename, host='127.0.0.1', port=5001):
    server_socket = socket.socket()
    server_socket.bind((host, port))
    server_socket.listen(1)   
    print("Server is waiting for connection...")

    conn, addr = server_socket.accept()
    print(f"Connected by {addr}")

    with open(filename, 'rb') as f:
        data = f.read()
        conn.sendall(data)
        print("File sent successfully!")

    conn.close()
    server_socket.close()

if __name__ == "__main__":
    send_file("source.pdf")
