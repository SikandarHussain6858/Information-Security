from task2 import desInitialPermutation

FP_TABLE = [
    40,8,48,16,56,24,64,32,
    39,7,47,15,55,23,63,31,
    38,6,46,14,54,22,62,30,
    37,5,45,13,53,21,61,29,
    36,4,44,12,52,20,60,28,
    35,3,43,11,51,19,59,27,
    34,2,42,10,50,18,58,26,
    33,1,41,9,49,17,57,25
]

def set_bit(bytearr: bytearray, pos: int, value: int):
    pos -= 1 
    byte_index = pos // 8
    bit_index = 7 - (pos % 8)
    if value:
        bytearr[byte_index] |= (1 << bit_index)
    else:
        bytearr[byte_index] &= ~(1 << bit_index)

def get_bit(bytearr: bytes, pos: int) -> int:
    pos -= 1 
    byte_index = pos // 8
    bit_index = 7 - (pos % 8)
    return (bytearr[byte_index] >> bit_index) & 1

def desFinalPermutation(block: bytes) -> bytes:
    
    if len(block) != 8:
        raise ValueError("Block must be exactly 8 bytes (64 bits)")

    out = bytearray(8)
    for out_pos, in_pos in enumerate(FP_TABLE, start=1):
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

    ip_block = desInitialPermutation(block)
    print("After Initial Permutation (hex):", ip_block.hex().upper())

    fp_block = desFinalPermutation(ip_block)
    print("After Final Permutation (hex):", fp_block.hex().upper())

    print("\nCheck: FP(IP(block)) == Original? ->", fp_block == block)
