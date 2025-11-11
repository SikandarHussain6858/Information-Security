# Columnar transposition encryption and decryption
# Plaintext: "Believe you can and you are halfway there"
# Key: "GREAT"

from math import ceil

def normalize_text(s):
    # Remove non-alphabetic characters and make uppercase
    return ''.join(ch.upper() for ch in s if ch.isalpha())

def column_order(key):
    # Determine column order based on sorted letters of the key
    pairs = [(ch, i) for i, ch in enumerate(key.upper())]
    sorted_pairs = sorted(pairs, key=lambda x: (x[0], x[1]))
    return [i for (_ch, i) in sorted_pairs]

def encrypt_columnar(plaintext, key, padchar='X'):
    pt = normalize_text(plaintext)
    cols = len(key)
    rows = ceil(len(pt) / cols)
    padded_len = rows * cols
    pt_padded = pt.ljust(padded_len, padchar)
    
    grid = [list(pt_padded[i*cols:(i+1)*cols]) for i in range(rows)]
    order = column_order(key)
    

    ciphertext = ''
    for col in order:
        for r in range(rows):
            ciphertext += grid[r][col]
    return ciphertext

def decrypt_columnar(ciphertext, key, padchar='X'):
    cols = len(key)
    rows = ceil(len(ciphertext) / cols)
    order = column_order(key)
    
    col_len = rows
    col_texts = {}
    idx = 0
    
    # Split ciphertext into columns following sorted order
    for col in order:
        col_texts[col] = ciphertext[idx:idx+col_len]
        idx += col_len

    # Rebuild grid
    grid = [['' for _ in range(cols)] for _ in range(rows)]
    for c in range(cols):
        colstr = col_texts[c]
        for r in range(rows):
            grid[r][c] = colstr[r]

    # Read row-wise
    pt_padded = ''.join(''.join(row) for row in grid)
    plaintext = pt_padded.rstrip(padchar)
    return plaintext

# Example run
if __name__ == "__main__":
    plaintext = "Believe you can and you are halfway there"
    key = "GREAT"
    
    ciphertext = encrypt_columnar(plaintext, key)
    print("---------------------------------")
    print("Normalized plaintext:", normalize_text(plaintext))
    print("---------------------------------")
    print("Ciphertext:", ciphertext)
    print("---------------------------------")
    decrypted = decrypt_columnar(ciphertext, key)
    print("Decrypted (normalized):", decrypted)
