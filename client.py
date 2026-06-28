import base64
import socket

from Crypto.Cipher import AES
from Crypto.Util.Padding import pad


KEY = b"thisisaverysecre"
HOST = "127.0.0.1"
PORT = 9999


def encrypt_aes(plain_text, key):
    cipher = AES.new(key, AES.MODE_CBC)
    cipher_text = cipher.encrypt(pad(plain_text.encode(), AES.block_size))
    return base64.b64encode(cipher.iv + cipher_text).decode()


def main():
    client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    client.connect((HOST, PORT))

    message = "Hyperloop Pod Sending Secure Data"
    encrypted_message = encrypt_aes(message, KEY)

    print(f"Sending encrypted data: {encrypted_message}")
    client.send(encrypted_message.encode())
    client.close()


if __name__ == "__main__":
    main()
