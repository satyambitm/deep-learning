import socket

def remote_method(data):
    return f"Hello, {data}! This is a response from the server."

s = socket.socket()
s.bind(('127.0.0.1', 750))
s.listen(1)
print("Server waiting for connection...")

conn, addr = s.accept()
print("Connected with:", addr)

data = conn.recv(1024).decode()
response = remote_method(data)
conn.send(response.encode())

conn.close()
s.close()
