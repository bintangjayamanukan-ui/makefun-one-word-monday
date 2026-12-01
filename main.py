#!/usr/bin/env python3
"""Entry program for make.fun "One Word for Monday" (program/v1).

Writes exactly one word to stand in for Monday to /output/entry.txt.
Gate: UTF-8 text, 1-20 characters, not only whitespace.
"""
import os

ENTRY = "Mournay"

def main():
    assert 1 <= len(ENTRY) <= 20, f"entry must be 1-20 chars, got {len(ENTRY)}"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert len(ENTRY.split()) == 1, "entry must be exactly one word"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to /output/entry.txt")

if __name__ == "__main__":
    main()
