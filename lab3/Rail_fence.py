def RailfenceEncryption(plaintext,key):
    text = plaintext.replace(" ","").upper()
    rail = ['' for _ in range(key)]
    row = 0
    step = 1

    for char in text:
        rail[row]+=char
        if row == 0:
            step = 1
        elif row == key-1:
            step =-1

        row = row + step
    

    cipher_text = ''.join(rail)
    return cipher_text

def RailfenceDecryption(ciphertext,key):
    text = ciphertext.replace(" ","").upper()
    n = len(text)
    matrix = [['' for _ in range(n)] for _ in range(key)]
    row = 0
    step = 1

    for col in range(n):
        matrix[row][col] = '?'
        if row == 0:
            step = 1
        elif row == key-1:
            step = -1
        row = row + step

    index = 0
    for r in range(key):
        for c in range(n):
            if matrix[r][c] == '?' and index < n:
                matrix[r][c]=ciphertext[index]
                index += 1

    
    plaintext = ''
    row , step = 0,1
    
    for col in range(n):
        plaintext += matrix[row][col]
        if row == 0:
            step = 1
        elif row == key -1:
            step = -1
        row = row + step
    
    return plaintext



print("---------Rail Fence Encryption/Decryption---------")
print("1.Encryption\n2.Decryption")

choice = int(input("Enter Your choice :"))

if choice == 1:
    plaintext = input("Enter the plaintext: ")
    key = int(input("Enter the key (number of rails): "))
    encrypted = RailfenceEncryption(plaintext, key).upper()
    print(f"Encrypted text: {encrypted}")

elif choice == 2:
    ciphertext = input("Enter the ciphertext: ")
    key = int(input("Enter the key (number of rails): "))
    decrypted = RailfenceDecryption(ciphertext, key)
    print(f"Decrypted text: {decrypted}")

else:
    print("Invalid choice! Please select 1 or 2.")
