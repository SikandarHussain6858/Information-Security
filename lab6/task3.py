
import argparse
import time
import sys
from pathlib import Path

DEFAULT_WORDLIST = r"D:\Information Security\lab6\CommonPasswordList.txt"

def parse_args():
    p = argparse.ArgumentParser(description="Compare a local password against a wordlist (local only).")
    p.add_argument("-w", "--wordlist", default=DEFAULT_WORDLIST,
                   help=f"Path to password list file (default: {DEFAULT_WORDLIST})")
    p.add_argument("-i", "--insensitive", action="store_true",
                   help="Case-insensitive comparison (lowercases both sides).")
    p.add_argument("-p", "--progress", type=int, default=0,
                   help="Print progress every N attempts (0 = no progress).")
    return p.parse_args()

def normalize(s: str, insensitive: bool) -> str:
    s = s.rstrip("\r\n")
    return s.lower() if insensitive else s

def main():
    args = parse_args()
    wl_path = Path(args.wordlist)

    if not wl_path.exists():
        print(f"Error: wordlist file not found: {wl_path}", file=sys.stderr)
        sys.exit(2)
    if not wl_path.is_file():
        print(f"Error: path exists but is not a file: {wl_path}", file=sys.stderr)
        sys.exit(2)

    try:

        password = input("Enter password to match (local only): ").strip()
    except (KeyboardInterrupt, EOFError):
        print("\nInput cancelled. Exiting.", file=sys.stderr)
        sys.exit(1)

    if password == "":
        print("Empty password entered — exiting.", file=sys.stderr)
        sys.exit(1)

    target = normalize(password, args.insensitive)

    attempts = 0
    found = False
    found_line = None
    found_candidate = None

    start = time.perf_counter()
    try:
        with wl_path.open("r", encoding="utf-8", errors="ignore") as fh:
            for line_number, line in enumerate(fh, start=1):
                attempts += 1
                # strip trailing newline/CR only
                candidate_raw = line.rstrip("\r\n")
                candidate = normalize(candidate_raw, args.insensitive)

                if candidate == target:
                    found = True
                    found_line = line_number
                    found_candidate = candidate_raw
                    break

                if args.progress and attempts % args.progress == 0:
                    elapsed = time.perf_counter() - start
                    print(f"[progress] attempts={attempts:,}  elapsed={elapsed:.2f}s  last_sample='{candidate_raw[:60]}'", flush=True)

    except KeyboardInterrupt:
        print("\nInterrupted by user.", file=sys.stderr)

    elapsed = time.perf_counter() - start

    print("\n=== Result ===")
    print(f"Wordlist: {wl_path}")
    print(f"Attempts: {attempts:,}")
    print(f"Time elapsed: {elapsed:.6f} seconds")

    if found:
        print(f"Password FOUND on line {found_line}: '{found_candidate}'")
    else:
        print("Password NOT FOUND in the provided wordlist.")

if __name__ == "__main__":
    main()
