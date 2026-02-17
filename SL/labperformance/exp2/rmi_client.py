import socket

s = socket.socket()
s.connect(('127.0.0.1', 750))

name = input("Enter your name: ")
s.send(name.encode())

response = s.recv(1024).decode()
print("Response from server:", response)

s.close()
