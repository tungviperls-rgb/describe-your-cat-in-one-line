#!/usr/bin/env python3
"""Describe Your Cat in One Line — make.fun entry.

Writes one line describing the cat (first-person, one exact detail
only this cat could have) to the grader's output path
$MAKEFUN_OUTPUT_DIR/entry.txt, and prints it to stdout.
"""

import os
import stat
import sys

LINE = (
    "I'm Miso. Every morning at 4 a.m. I sit on your chest until you wake, "
    "then I eat one leaf of the basil plant \u2014 214 mornings running, "
    "and the plant is now mostly me."
)


def main() -> int:
    # The gate (kit RULES.txt): /output/entry.txt, UTF-8, 1-200 chars,
    # one line, not only whitespace. The grader passes the directory
    # in MAKEFUN_OUTPUT_DIR; default to /output when it is unset.
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)

    line = LINE.strip()
    if not line or len(line) > 200 or "\n" in line:
        print(f"entry invalid: {len(line)} chars", file=sys.stderr)
        return 1

    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    # The grader reads outputs as another user: leave the file readable.
    os.chmod(path, 0o644 | stat.S_IMODE(os.stat(path).st_mode) & 0o600)

    print(line)
    print(f"({len(line)} characters)", file=sys.stderr)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
