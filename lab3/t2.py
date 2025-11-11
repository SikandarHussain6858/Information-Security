def RailfenceDecryption(ciphertext, key, show_matrix=False):
    """
    Decrypt using Rail Fence Cipher.
    If show_matrix=True, display the matrix after filling ciphertext.
    """
    text = ciphertext.replace(" ", "").upper()
    n = len(text)
    # Step 1: mark zig-zag pattern
    matrix = [[' ' for _ in range(n)] for _ in range(key)]
    row, step = 0, 1

    for col in range(n):
        matrix[row][col] = '?'  # mark where letter goes
        if row == 0:
            step = 1
        elif row == key - 1:
            step = -1
        row += step

    # Step 2: fill ciphertext row by row
    index = 0
    for r in range(key):
        for c in range(n):
            if matrix[r][c] == '?' and index < n:
                matrix[r][c] = text[index]
                index += 1

    # Optionally display the matrix
    if show_matrix:
        print("Matrix for key =", key)
        for r in matrix:
            print(' '.join(r))
        print()

    # Step 3: read zig-zag to reconstruct plaintext
    plaintext = ''
    row, step = 0, 1
    for col in range(n):
        plaintext += matrix[row][col]
        if row == 0:
            step = 1
        elif row == key - 1:
            step = -1
        row += step

    return plaintext  # uppercase already


def rail_fence_brute_force(ciphertext):
    """
    Try all possible keys (2 to len(ciphertext)) to brute-force Rail Fence cipher.
    Also display matrix for each key.
    """
    ciphertext = ciphertext.replace(" ", "").upper()
    n = len(ciphertext)
    print(f"Brute-forcing ciphertext: {ciphertext}\n")

    for key in range(2, n + 1):
        decrypted = RailfenceDecryption(ciphertext, key, show_matrix=True)
        print(f"Key {key:2}: {decrypted}")
        print("-" * 40)


# ------------------ Testing ------------------

print("---- Test Ciphertext ----\n")

rail_fence_brute_force("HOLELWRDLOX")
