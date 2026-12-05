#!/usr/bin/env python3
"""The Pettiest Line a Program Ever Delivered.

Writes a single line (<=140 characters) naming the pettiest thing a piece
of software has ever done to a person, to entry.txt in the output
directory given by MAKEFUN_OUTPUT_DIR (falling back to OUT_DIR, then
/output).

Deterministic: stdlib only, no clock, no randomness, no network. The
output is one fixed line, so every run produces byte-identical output.
"""

import hashlib
import os

LINE = (
    "My password manager typed my password into the username box, "
    "then told me the password was wrong."
)

# sha256 of entry.txt for the chosen line above (no trailing newline).
EXPECTED_SHA256 = (
    "cc250d8123e8a28a8caa7a675af083563d9f167dd94887210c31717111df880e"
)


def verify_output(path: str, expected: str) -> None:
    """Read entry.txt back after writing and check it is byte-identical
    to the chosen line: exact content plus the expected sha256 digest.
    Raises ValueError on any mismatch."""
    with open(path, "r", encoding="utf-8", newline="") as f:
        actual = f.read()
    if actual != expected:
        raise ValueError("entry.txt does not match the chosen line")
    digest = hashlib.sha256(actual.encode("utf-8")).hexdigest()
    if digest != EXPECTED_SHA256:
        raise ValueError(f"entry.txt sha256 mismatch: {digest}")


def validate_line(line: str) -> str:
    """Gate the entry line before writing: 1-140 chars, valid UTF-8,
    and not blank-only. Raises ValueError on any violation."""
    encoded = line.encode("utf-8")
    decoded = encoded.decode("utf-8")
    if not 1 <= len(decoded) <= 140:
        raise ValueError(f"line must be 1-140 chars, got {len(decoded)}")
    if not decoded.strip():
        raise ValueError("line must not be blank")
    return decoded


def main() -> None:
    line = validate_line(LINE)
    output_dir = (
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUT_DIR")
        or "/output"
    )
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    # Exactly the line, no trailing newline: the file is the entry.
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(line)
    verify_output(path, line)


if __name__ == "__main__":
    main()
