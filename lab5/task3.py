def desRoundPermutation(block32):

    # ensures the input fits in 32 bits
    block32 = block32 & 0xFFFFFFFF

    # DES Round Permutation Table
    RP = [
        16, 7, 20, 21,
        29, 12, 28, 17,
        1, 15, 23, 26,
        5, 18, 31, 10,
        2, 8, 24, 14,
        32, 27, 3, 9,
        19, 13, 30, 6,
        22, 11, 4, 25
    ]

    result = 0

    # Perform permutation according to RP table
    for pos in RP:
        bit = (block32 >> (32 - pos)) & 1
        result = (result << 1) | bit

    return result

input_block = 0xA1B2C3D4


output_block = desRoundPermutation(input_block)

print(f"Input (32-bit):  {input_block:032b}")
print(f"Output (32-bit): {output_block:032b}")
print(f"Output (Hex):    {output_block:08X}")
