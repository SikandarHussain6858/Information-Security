IP_TABLE = [
    58,50,42,34,26,18,10,2,
    60,52,44,36,28,20,12,4,
    62,54,46,38,30,22,14,6,
    64,56,48,40,32,24,16,8,
    57,49,41,33,25,17,9,1,
    59,51,43,35,27,19,11,3,
    61,53,45,37,29,21,13,5,
    63,55,47,39,31,23,15,7
]

def get_bit(block: bytes, pos: int) -> int:
   
    bit_index = pos - 1
    byte_index = bit_index // 8
    bit_in_byte = 7 - (bit_index % 8) 
    return (block[byte_index] >> bit_in_byte) & 1

def set_bit(block: bytearray, pos: int, value: int):

    bit_index = pos - 1
    byte_index = bit_index // 8
    bit_in_byte = 7 - (bit_index % 8)
    if value == 1:
        block[byte_index] |= (1 << bit_in_byte)
    else:
        block[byte_index] &= ~(1 << bit_in_byte)

def desInitialPermutation(block: bytes) -> bytes:

    if len(block) != 8:
        raise ValueError("Block must be exactly 8 bytes (64 bits)")
    
    out = bytearray(8)
    for out_pos, in_pos in enumerate(IP_TABLE, start=1):
        bit = get_bit(block, in_pos)
        set_bit(out, out_pos, bit)
    return bytes(out)
def bytes_to_bits(block: bytes) -> str:
    return " ".join(f"{byte:08b}" for byte in block)

if __name__ == "__main__":
    text = input("Enter 8 characters of plaintext: ")
    if len(text) < 8:
        text = text.ljust(8, "\x00") 
    
    block = text.encode("utf-8")[:8] 
    print("\nOriginal Block (hex):", block.hex().upper())
    print("Original Block (bits):", bytes_to_bits(block))
    
    ip_block = desInitialPermutation(block)
    print("\nAfter Initial Permutation (hex):", ip_block.hex().upper())
    print("After Initial Permutation (bits):", bytes_to_bits(ip_block))
