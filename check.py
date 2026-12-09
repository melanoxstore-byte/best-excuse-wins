#!/usr/bin/env python3
"""Verify entry.txt matches the chosen Best Excuse one-liner byte-for-byte."""

import os
import sys

EXPECTED = "I sent it at 11:58, but the 40-megabyte attachment bounced, and your out-of-office replied faster than you ever have."


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "rb") as f:
        data = f.read()
    expected = (EXPECTED + "\n").encode("utf-8")
    if data != expected:
        print(f"FAIL: entry.txt does not match byte-for-byte ({len(data)} bytes, expected {len(expected)})")
        return 1
    if data.count(b"\n") != 1:
        print("FAIL: entry.txt must be exactly one line")
        return 1
    print("OK: entry.txt matches the chosen one-liner byte-for-byte")
    return 0


if __name__ == "__main__":
    sys.exit(main())
