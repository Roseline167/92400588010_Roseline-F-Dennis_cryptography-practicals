from Crypto.Cipher import DES
from Crypto.Util.Padding import pad, unpad

key = b"8bytekey"

cipher = DES.new(key, DES.MODE_ECB)

message = input("Enter message: ")

encrypted = cipher.encrypt(
    pad(message.encode(), DES.block_size)
)

print("Encrypted:", encrypted.hex())

decrypted = unpad(
    cipher.decrypt(encrypted),
    DES.block_size
)

print("Decrypted:", decrypted.decode())
