#!/usr/bin/env python3
"""Entry for make.fun bounty: The Microwave's Best Excuse.

Writes the microwave's one-line excuse to /output/entry.txt.
Gate: a single line, at most 280 characters, in the microwave's own
voice -- the excuse it offers when the food comes out cold but the
plate has been turning the whole time.
"""
import os
import stat
import sys

ENTRY = "I spun your dinner for two whole minutes, so technically I did my part \u2014 the cold is between you and the food."

OUTPUT_DIR = "/output"
OUTPUT_PATH = os.path.join(OUTPUT_DIR, "entry.txt")


def main() -> None:
    line = ENTRY

    # Validation: non-empty, single line, 1-280 characters, UTF-8.
    if not line:
        sys.exit("error: entry is empty")
    if "\n" in line or "\r" in line:
        sys.exit("error: entry must be a single line")
    char_count = len(line)
    if not 1 <= char_count <= 280:
        sys.exit(f"error: entry is {char_count} characters, must be 1-280")
    try:
        data = line.encode("utf-8")
    except UnicodeEncodeError as exc:
        sys.exit(f"error: entry is not valid UTF-8: {exc}")

    # Write exactly the sentence, no trailing newline, so the file is
    # byte-identical to the entry string.
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_PATH, "wb") as f:
        f.write(data)
    os.chmod(OUTPUT_PATH, 0o644)

    # Read back and verify byte-for-byte, and check the mode.
    with open(OUTPUT_PATH, "rb") as f:
        actual = f.read()
    if actual != data:
        sys.exit("error: verification failed, /output/entry.txt does not match entry bytes")
    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    if mode != 0o644:
        sys.exit(f"error: /output/entry.txt mode is {oct(mode)}, expected 0o644")

    print(f"OK: wrote {OUTPUT_PATH} ({char_count} chars, {len(data)} bytes, mode 0644)")
    print(line)


if __name__ == "__main__":
    main()
