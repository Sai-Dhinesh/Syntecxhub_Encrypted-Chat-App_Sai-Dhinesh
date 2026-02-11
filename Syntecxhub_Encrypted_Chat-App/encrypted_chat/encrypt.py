from Crypto.Cipher import AES
from Crypto.Random import get_random_bytes
import base64

KEY = b'my16byteAESkey!!'  # Must be 16, 24, or 32 bytes

def pad(msg):
    return msg + b' ' * (AES.block_size - len(msg) % AES.block_size)

def encrypt(msg: str) -> str:
    raw = pad(msg.encode('utf-8'))
    cipher = AES.new(KEY, AES.MODE_ECB)
    encrypted = cipher.encrypt(raw)
    return base64.b64encode(encrypted).decode('utf-8')

def decrypt(enc_msg: str) -> str:
    enc = base64.b64decode(enc_msg)
    cipher = AES.new(KEY, AES.MODE_ECB)
    return cipher.decrypt(enc).rstrip(b' ').decode('utf-8')
