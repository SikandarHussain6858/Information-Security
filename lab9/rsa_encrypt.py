from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

# Load public key
with open("D:\Information Security\lab9\public.pem", "rb") as f:
    public_key = RSA.import_key(f.read())

# Read file content
with open("D:\Information Security\lab9\sample.txt", "rb") as f:
    data = f.read()

# Encrypt data
cipher = PKCS1_OAEP.new(public_key)
encrypted_data = cipher.encrypt(data)

# Save encrypted file
with open("encrypted.bin", "wb") as f:
    f.write(encrypted_data)

print("File encrypted successfully! Saved as encrypted.bin")
