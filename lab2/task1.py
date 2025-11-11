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


def prepare_plain_text(text):
    text = text.upper().replace('J','I').replace(" ","")

    diagraph = []
    i = 0
    while i < len(text):
        a = text[i]
        if (i+1) < len(text):
            b = text[i + 1]
            if (a == b):
                diagraph.append(a + 'X')
                i += 1
            else:
                diagraph.append(a + b)
                i += 2
        else:
            diagraph.append(a + 'X')
            i += 1
    return diagraph


def find_position(matrix, letter):  # fixed spelling
    for row_idx, row in enumerate(matrix):
        if letter in row:
            return row_idx, row.index(letter)
    return None


def encrypt_pair(pair, matrix):
    a, b = pair
    (row_a , col_a) = find_position(matrix, a)
    (row_b , col_b) = find_position(matrix, b)
    
    if row_a == row_b:  # same row
        new_a = matrix[row_a][(col_a + 1) % 5]
        new_b = matrix[row_b][(col_b + 1) % 5]
        return new_a + new_b
    elif col_a == col_b:  # same column
        new_a = matrix[(row_a + 1) % 5][col_a]
        new_b = matrix[(row_b + 1) % 5][col_b]
        return new_a + new_b
    else:  # rectangle rule
        new_a = matrix[row_a][col_b]
        new_b = matrix[row_b][col_a]
        return new_a + new_b


def encrypt_playfair(plaintext, key):
    matrix = generate_key_matrix(key)
    digraphs = prepare_plain_text(plaintext)
    ciphertext = ''.join(encrypt_pair(pair, matrix) for pair in digraphs)
    return ciphertext


# Main program
key = input("Write the key: ")
plaintext = input("Write the Plaintext: ")

matrix = generate_key_matrix(key)
print("\nKey Matrix:")
for row in matrix:
    print(' '.join(row))

ciphertext = encrypt_playfair(plaintext, key)

print("\n*********************************")
print("Key word --------> ",key)
print("Plain Text ------>",plaintext)
print("Ciphertext------->:", ciphertext)
