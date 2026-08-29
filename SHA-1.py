import hashlib

text = input("Enter text: ")

result = hashlib.sha1(text.encode())

print("SHA-1 Hash:", result.hexdigest())
