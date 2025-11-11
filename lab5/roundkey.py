def generateRoundKeys(key64):
 

    # --- Permuted Choice 1 (PC-1): 64 → 56 bits ---
    PC1 = [
        57,49,41,33,25,17,9,
        1,58,50,42,34,26,18,
        10,2,59,51,43,35,27,
        19,11,3,60,52,44,36,
        63,55,47,39,31,23,15,
        7,62,54,46,38,30,22,
        14,6,61,53,45,37,29,
        21,13,5,28,20,12,4
    ]

    # --- Permuted Choice 2 (PC-2): 56 → 48 bits ---
    PC2 = [
        14,17,11,24,1,5,
        3,28,15,6,21,10,
        23,19,12,4,26,8,
        16,7,27,20,13,2,
        41,52,31,37,47,55,
        30,40,51,45,33,48,
        44,49,39,56,34,53,
        46,42,50,36,29,32
    ]

    # --- Left shift schedule for each of the 16 rounds ---
    LEFT_SHIFTS = [1,1,2,2,2,2,2,2,1,2,2,2,2,2,2,1]

    # --- Helper: generic permutation function ---
    def permute(block, block_size, table):
        out = 0
        for pos in table:
            out = (out << 1) | ((block >> (block_size - pos)) & 1)
        return out

    # --- Helper: left-rotate a 28-bit value ---
    def left_rotate_28(value, shifts):
        value &= (1 << 28) - 1
        return ((value << shifts) & ((1 << 28) - 1)) | (value >> (28 - shifts))

    # --- Step 1: Apply PC-1 to 64-bit key to get 56 bits ---
    key56 = permute(key64, 64, PC1)

    # --- Step 2: Split into two 28-bit halves ---
    C = (key56 >> 28) & ((1 << 28) - 1)
    D = key56 & ((1 << 28) - 1)

    # --- Step 3: Generate 16 round keys ---
    round_keys = []
    for shift in LEFT_SHIFTS:
        # Rotate both halves
        C = left_rotate_28(C, shift)
        D = left_rotate_28(D, shift)

        # Combine halves (56 bits)
        combined = (C << 28) | D

        # Apply PC-2 to get 48-bit round key
        round_key = permute(combined, 56, PC2)

        round_keys.append(round_key & 0xFFFFFFFFFFFF)  # 48 bits

    return round_keys
