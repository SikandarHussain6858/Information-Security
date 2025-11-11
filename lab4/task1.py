def desPlaintextBlock(plaintext: str) -> list[bytes]:
    
    data = plaintext.encode("utf-8")  
    
    blocks = []
    for i in range(0, len(data), 8):
        block = data[i:i+8]
        if len(block) < 8:
            block += b'\x00' * (8 - len(block))  
        blocks.append(block)
    
    return blocks

def bytes_to_bits(block: bytes) -> str:
    return " ".join(f"{byte:08b}" for byte in block)

# --- Main Program ---
if __name__ == "__main__":
    text = input("Enter plaintext: ")
    
    blocks = desPlaintextBlock(text)
    
    print("\n--- Results ---")
    print("Plaintext:", text)
    print("Number of 64-bit blocks:", len(blocks))
    
    for i, block in enumerate(blocks, 1):
        print(f"\nBlock {i}:")
        print(" Hex :", block.hex().upper())
        print(" Bits:", bytes_to_bits(block))
