from Crypto.PublicKey import RSA
from Crypto.Cipher import PKCS1_OAEP

# Load private key
with open("D:\Information Security\lab9\private.pem", "rb") as f:
    private_key = RSA.import_key(f.read())

# Read encrypted file
with open("D:\Information Security\lab9\encrypted.bin", "rb") as f:
    encrypted_data = f.read()

# Decrypt data
cipher = PKCS1_OAEP.new(private_key)
decrypted_data = cipher.decrypt(encrypted_data)

# Save decrypted text
with open("decrypted.txt", "wb") as f:
    f.write(decrypted_data)

print("Decryption complete! Saved as decrypted.txt")
