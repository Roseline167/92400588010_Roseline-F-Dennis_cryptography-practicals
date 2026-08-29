from cryptography.fernet import Fernet

# Generate key
key = Fernet.generate_key()

# Create Fernet object
cipher = Fernet(key)

message = input("Enter message: ")

# Encrypt
encrypted_message = cipher.encrypt(message.encode())

print("Encrypted Message:", encrypted_message)

# Decrypt
decrypted_message = cipher.decrypt(encrypted_message)

print("Decrypted Message:", decrypted_message.decode())
