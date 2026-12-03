#!/usr/bin/env python3
"""The One Percent Excuse — a laptop's excuse for dying at 1% battery.

Prints exactly one line to stdout and writes the same line to
$MAKEFUN_OUTPUT_DIR/entry.txt. Python 3.13, standard library only.
"""

import os
import sys

LINE = "I didn't die at one percent \u2014 I quit, and I took your unsaved document with me as severance."

# Gate guard: the entry must be one line, 1-200 chars, no stray whitespace.
assert "\n" not in LINE and 1 <= len(LINE) <= 200
assert LINE == LINE.strip() and "  " not in LINE


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8", newline="\n") as f:
            f.write(LINE)  # no trailing newline: the file is exactly the line
        os.chmod(path, 0o644)
    sys.stdout.write(LINE + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
