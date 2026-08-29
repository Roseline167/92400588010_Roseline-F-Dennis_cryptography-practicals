import random
import string

def generate_key(length):
    return ''.join(
        random.choice(string.ascii_uppercase)
        for i in range(length)
    )

def encrypt(message, key):
    encrypted = ""

    for i in range(len(message)):
        encrypted += chr(
            (ord(message[i].upper()) - 65 +
             ord(key[i]) - 65) % 26 + 65
        )

    return encrypted


message = input("Enter message: ")

# Remove spaces
message = message.replace(" ", "")

key = generate_key(len(message))

cipher_text = encrypt(message, key)

print("Message:", message.upper())
print("Key:", key)
print("Encrypted Text:", cipher_text)
