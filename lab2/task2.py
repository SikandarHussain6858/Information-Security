import string

def generate_key_matrix(key):
    key = key.upper().replace('J','I')
    matrix = []
    used = set()
    for char in key:
        if char.isalpha() and char not in used:
            matrix.append(char)
            used.add(char)
            
    for char in string.ascii_uppercase:
        if char == 'J':
            continue
        if char not in used:
            matrix.append(char)

    return [matrix[i*5:(i+1)*5] for i in range(5)]


def find_position(matrix, letter):
    for row_idx, row in enumerate(matrix):
        if letter in row:
            return row_idx, row.index(letter)
    return None


def decrypt_pair(pair, matrix):
    a, b = pair
    (row_a , col_a) = find_position(matrix, a)
    (row_b , col_b) = find_position(matrix, b)
    
    if row_a == row_b:  # same row → shift LEFT
        new_a = matrix[row_a][(col_a - 1) % 5]
        new_b = matrix[row_b][(col_b - 1) % 5]
        return new_a + new_b
    elif col_a == col_b:  # same column → shift UP
        new_a = matrix[(row_a - 1) % 5][col_a]
        new_b = matrix[(row_b - 1) % 5][col_b]
        return new_a + new_b
    else:  # rectangle rule same as encryption
        new_a = matrix[row_a][col_b]
        new_b = matrix[row_b][col_a]
        return new_a + new_b


def decrypt_playfair(ciphertext, key):
    matrix = generate_key_matrix(key)
    # Split ciphertext into digraphs of two letters
    digraphs = [ciphertext[i:i+2] for i in range(0, len(ciphertext), 2)]
    plaintext = ''.join(decrypt_pair(pair, matrix) for pair in digraphs)
    return plaintext


# Main program
key = input("Write the key: ")
ciphertext = input("Write the Ciphertext: ")

matrix = generate_key_matrix(key)
print("\nKey Matrix:")
for row in matrix:
    print(' '.join(row))

plaintext = decrypt_playfair(ciphertext, key)

print("\n*********************************")
print("Key word --------> ", key)
print("Ciphertext------->", ciphertext)
print("Decrypted Text -->", plaintext)
