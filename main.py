import base64
import socket

from Crypto.Cipher import AES
from Crypto.Util.Padding import unpad


KEY = b"thisisaverysecre"
HOST = "0.0.0.0"
PORT = 9999


def decrypt_aes(cipher_text, key):
    raw_data = base64.b64decode(cipher_text)
    iv = raw_data[:AES.block_size]
    payload = raw_data[AES.block_size:]
    cipher = AES.new(key, AES.MODE_CBC, iv)
    return unpad(cipher.decrypt(payload), AES.block_size).decode()


def main():
    server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    server.bind((HOST, PORT))
    server.listen(1)
    print("Control Center Ready: listening for secure data...")

    conn, addr = server.accept()
    print(f"Connection established from {addr}")

    encrypted_message = conn.recv(1024).decode()
    print(f"Encrypted data received: {encrypted_message}")

    decrypted_message = decrypt_aes(encrypted_message, KEY)
    print(f"Decrypted message: {decrypted_message}")

    conn.close()
    server.close()


if __name__ == "__main__":
    main()
