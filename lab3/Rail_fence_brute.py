def RailfenceDecryption(ciphertext, key):
    text = ciphertext.replace(" ", "").upper()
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
        row += step

    index = 0
    for r in range(key):
        for c in range(n):
            if matrix[r][c] == '?' and index < n:
                matrix[r][c] = text[index]
                index += 1

 
    plaintext = ''
    row, step = 0, 1
    for col in range(n):
        plaintext += matrix[row][col]
        if row == 0:
            step = 1
        elif row == key - 1:
            step = -1
        row += step

    return plaintext 


def rail_fence_brute_force(ciphertext):
    
    ciphertext = ciphertext.replace(" ", "").upper()
    n = len(ciphertext)
    print(f"Brute-forcing ciphertext: {ciphertext}\n")

    for key in range(2, n + 1):
        try:
            decrypted = RailfenceDecryption(ciphertext, key)
            print(f"Key {key:2}: {decrypted}")
        except Exception as e:
            print(f"Key {key:2}: Error - {e}")


print("--------- Testing Ciphertexts -------\n")
rail_fence_brute_force("HOLELWRDLOX")
print("\n-------------------------\n")
rail_fence_brute_force("AAXTKTNXTCDWXAAX")
print("\n-------------------------\n")
rail_fence_brute_force("CYTGAHRPORPY")
