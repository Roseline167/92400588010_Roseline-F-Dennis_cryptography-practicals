# Publicly shared values
p = 23
g = 5

# Private keys
a = 6
b = 15

# Calculate public keys
A = (g ** a) % p
B = (g ** b) % p

# Calculate shared secret
shared_key_alice = (B ** a) % p
shared_key_bob = (A ** b) % p

print("Public value of Alice:", A)
print("Public value of Bob:", B)

print("Shared key calculated by Alice:", shared_key_alice)
print("Shared key calculated by Bob:", shared_key_bob)
