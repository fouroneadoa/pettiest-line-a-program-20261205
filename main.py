#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes a single line (<=140 characters) naming the pettiest thing a piece
of software has ever done to a person, to entry.txt in the output
directory given by MAKEFUN_OUTPUT_DIR (falling back to OUT_DIR, then
/output).

Deterministic: stdlib only, no clock, no randomness, no network. The
output is one fixed line, so every run produces byte-identical output.
"""

import os

LINE = (
    "My password manager typed my password into the username box, "
    "then told me the password was wrong."
)


def main() -> None:
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUT_DIR")
        or "/output"
    )
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Exactly the line, no trailing newline: the file is the entry.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
