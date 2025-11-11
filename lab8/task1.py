import binascii
from Crypto.Cipher import AES

HEX_ALPHABET = "0123456789abcdef"


def generate_caesar_shift_keys(base_key_hex: str):
    base = base_key_hex.lower()
    table = {c: i for i, c in enumerate(HEX_ALPHABET)}
    out = []
    for shift in range(1, 16):
        shifted_chars = []
        for ch in base:
            if ch in table:
                shifted_chars.append(HEX_ALPHABET[(table[ch] + shift) % 16])
            else:
                shifted_chars.append(ch)
        out.append(''.join(shifted_chars))
    return out


def decrypt_aes_256_ecb_hex(ciphertext_hex: str, key_hex: str):
    try:
        key = bytes.fromhex(key_hex)
        if len(key) != 32:
            raise ValueError("Key must be 32 bytes for AES-256.")
        cipher_bytes = bytes.fromhex(ciphertext_hex)
        cipher = AES.new(key, AES.MODE_ECB)
        plaintext_padded = cipher.decrypt(cipher_bytes)
        if plaintext_padded:
            pad = plaintext_padded[-1]
            if 1 <= pad <= AES.block_size and plaintext_padded.endswith(bytes([pad]) * pad):
                plaintext = plaintext_padded[:-pad]
            else:
                plaintext = plaintext_padded
        else:
            plaintext = plaintext_padded
        return plaintext.decode('utf-8', errors='replace')
    except Exception:
        return None


def _is_valid_hex(s: str, expected_len: int = None) -> bool:
    if not s:
        return False
    try:
        if expected_len and len(s) != expected_len:
            return False
        bytes.fromhex(s)
        return True
    except Exception:
        return False


def main():
    # Ask user for inputs (no defaults)
    while True:
        enc_key = input("Enter encrypted hexadecimal key (64 hex chars for AES-256): ").strip()
        if _is_valid_hex(enc_key, expected_len=64):
            break
        print("Invalid key. Please provide exactly 64 hex characters (0-9, a-f).")

    while True:
        enc_name = input("Enter encrypted Name (hex): ").strip()
        if _is_valid_hex(enc_name):
            break
        print("Invalid ciphertext hex for Name. Provide even-length hex string.")

    while True:
        enc_roll = input("Enter encrypted Roll (hex): ").strip()
        if _is_valid_hex(enc_roll):
            break
        print("Invalid ciphertext hex for Roll. Provide even-length hex string.")

    shifted_keys = generate_caesar_shift_keys(enc_key)

    # Show all 15 generated Caesar-shifted keys
    print("\n🔑 Generated 15 Caesar-shifted keys:")
    for i, key in enumerate(shifted_keys, start=1):
        print(f"Shift {i:2d} → {key}")

    print()
    print(f"ENCRYPTED NAME: {enc_name}")
    print(f"ENCRYPTED ROLL NO: {enc_roll}")
    print()

    for i, key in enumerate(shifted_keys, start=1):
        print(f"Using KEY (shift {i}): {key}")
        name_plain = decrypt_aes_256_ecb_hex(enc_name, key)
        roll_plain = decrypt_aes_256_ecb_hex(enc_roll, key)
        print("Name :", name_plain if name_plain is not None else "(decryption failed or invalid key)")
        print("Roll :", roll_plain if roll_plain is not None else "(decryption failed or invalid key)")
        print()

    print("Done.")


if __name__ == "__main__":
    main()
