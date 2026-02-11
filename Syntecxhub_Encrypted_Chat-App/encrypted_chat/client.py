import socket
from encrypt import encrypt, decrypt

client = socket.socket()
client.connect(("localhost", 9999))
print("🔐 Connected to server")

while True:
    msg = input("Client message: ")
    client.send(encrypt(msg).encode())

    data = client.recv(1024).decode()
    print("Encrypted reply:", data)
    print("Decrypted reply:", decrypt(data))
