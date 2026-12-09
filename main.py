#!/usr/bin/env python3
"""Best Excuse entry: writes the chosen one-liner to entry.txt.

The one-liner must be byte-identical in the output: a single line,
no trailing newline ambiguity, no extra whitespace.
"""

import os
import sys

LINE = "I sent it at 11:58, but the 40-megabyte attachment bounced, and your out-of-office replied faster than you ever have."

# Craft note: the joke works on a double reversal. The timestamp (11:58)
# proves the sender was on time, the bounced 40 MB attachment supplies a
# blameless technical failure, and the punchline flips the accusation: the
# only thing that answered instantly was the recipient's own out-of-office
# — the machine replied faster than the human ever does.


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    # Single line, exactly the chosen one-liner, terminated by one newline.
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    sys.exit(main())
