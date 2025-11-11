
import itertools
import time
import sys

alphabet = 'abcdefghijklmnopqrstuvwxyz'

password = input("Enter password (1-4 lowercase letters): ").strip()

if not (1 <= len(password) <= 4) or not password.islower() or not password.isalpha():
    print("Password must be 1 to 4 lowercase letters (a-z). Exiting.")
    sys.exit(1)

total_possible = sum(26 ** i for i in range(1, 5))
print(f"Total possible combinations to try (1..4 letters): {total_possible}")

start = time.time()
attempts = 0
found = False

for length in range(1, 5):
    # product yields tuples like ('a','a','a') — join to string
    for combo in itertools.product(alphabet, repeat=length):
        attempts += 1
        guess = ''.join(combo)
        if guess == password:
            elapsed = time.time() - start
            print(f"Password found: '{guess}'")
            print(f"Attempts: {attempts}")
            print(f"Length: {length}")
            print(f"Time elapsed: {elapsed:.6f} seconds")
            found = True
            break
    if found:
        break

if not found:
    elapsed = time.time() - start
    print("Password not found within 1..4 lowercase letters.")
    print(f"Attempts: {attempts}, Time elapsed: {elapsed:.6f} seconds")
