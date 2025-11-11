def desFinalPermutation(block64):

    block64 = block64 & 0xFFFFFFFFFFFFFFFF

    FP = [
        40, 8, 48, 16, 56, 24, 64, 32,
        39, 7, 47, 15, 55, 23, 63, 31,
        38, 6, 46, 14, 54, 22, 62, 30,
        37, 5, 45, 13, 53, 21, 61, 29,
        36, 4, 44, 12, 52, 20, 60, 28,
        35, 3, 43, 11, 51, 19, 59, 27,
        34, 2, 42, 10, 50, 18, 58, 26,
        33, 1, 41, 9, 49, 17, 57, 25
    ]

    result = 0
    for pos in FP:
        bit = (block64 >> (64 - pos)) & 1
        result = (result << 1) | bit

    return result

input_block = 0x0123456789ABCDEF

# Perform Final Permutation
output_block = desFinalPermutation(input_block)

# Display results
print(f"Input (64-bit):  {input_block:064b}")
print(f"Output (64-bit): {output_block:064b}")
print(f"Output (Hex):    {output_block:016X}")
