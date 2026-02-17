import socket

def receive_file(save_as, host='127.0.0.1', port=5001):
    client_socket = socket.socket()
    client_socket.connect((host, port))
    print("Connected to server...")

    with open(save_as, 'wb') as f:
        while True:
            data = client_socket.recv(1024)
            if not data:
                break
            f.write(data)

    print("File received successfully!")
    client_socket.close()

if __name__ == "__main__":
    receive_file("copy.pdf")
