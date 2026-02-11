import socket
from encrypt import encrypt, decrypt

server = socket.socket()
server.bind(("localhost", 9999))
server.listen(1)

print("🔐 Server started...")
conn, addr = server.accept()
print("Connected with", addr)

while True:
    data = conn.recv(1024).decode()
    print("Encrypted:", data)
    print("Decrypted:", decrypt(data))

    reply = input("Server reply: ")
    conn.send(encrypt(reply).encode())
