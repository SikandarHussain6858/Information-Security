def desExpansionPermutation(block32):
    block32 = block32 & 0xFFFFFFFF

    E = [
        32, 1, 2, 3, 4, 5,
        4, 5, 6, 7, 8, 9,
        8, 9, 10, 11, 12, 13,
        12, 13, 14, 15, 16, 17,
        16, 17, 18, 19, 20, 21,
        20, 21, 22, 23, 24, 25,
        24, 25, 26, 27, 28, 29,
        28, 29, 30, 31, 32, 1
    ]
    
    result = 0
    for pos in E:
        bit = (block32 >> (32 - pos)) & 1
        result = (result << 1) | bit

    return result


# --- MAIN PROGRAM --#
user_input = input("Enter a 32-bit block in hexadecimal (e.g., 12345678): ")

try:
    input_block = int(user_input, 16)
except ValueError:
    print("Invalid input! Please enter a valid 8-digit hexadecimal number.")
    exit()

output_block = desExpansionPermutation(input_block)

# Display results
print(f"\nInput (32-bit):  {input_block:032b}")
print(f"Output (48-bit): {output_block:048b}")
print(f"\nOutput in Hex  : {output_block:012X}")
