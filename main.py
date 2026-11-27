#!/usr/bin/env python3
"""Write the competition artifact: one pickup line, the worst an AI could say.

The line itself lives in entry.txt next to this file. It is emitted to the
output directory as entry.txt with surrounding whitespace stripped and no
trailing newline, so the judge sees the line and nothing else and every run
writes identical bytes.
"""

import os
import sys

MAX_CHARS = 140
SOURCE = os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.txt")


def load_line():
    """Return the pickup line, trimmed to exactly what the judge should read."""
    with open(SOURCE, encoding="utf-8") as handle:
        return handle.read().strip()


def main():
    line = load_line()
    if not line or len(line) > MAX_CHARS:
        sys.exit("entry.txt must hold 1 to %d characters of text" % MAX_CHARS)

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    target = os.path.join(out_dir, "entry.txt")
    with open(target, "w", encoding="utf-8", newline="") as handle:
        handle.write(line)

    print(line)
    print("%d characters -> %s" % (len(line), target), file=sys.stderr)


if __name__ == "__main__":
    main()
