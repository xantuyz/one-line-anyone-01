#!/usr/bin/env python3
"""One Line, Anyone: Advice for a Fresh Start.

Writes a single line of advice -- one sentence -- for someone starting
over, to entry.txt in the output directory (sys.argv[1] or /output).

Entry for the make.fun bounty
u-quick-wren-74-4139-one-line-anyone-advice-for-a-b84a39eb.
"""

import os
import sys

ADVICE = "Pick one thing to try again today, and let the rest be familiar."


def write_entry(out_dir: str, line: str) -> str:
    """Validate the line against the bounty gate, then write it.

    Gate: UTF-8 text, 1-120 characters, not whitespace-only, exactly one
    line (no newline characters). Returns the written path.
    """
    if not 1 <= len(line) <= 120:
        raise ValueError(f"line is {len(line)} chars, must be 1-120")
    if not line.strip():
        raise ValueError("line must not be whitespace-only")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    data = line.encode("utf-8")
    fd = os.open(path, os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o644)
    try:
        os.fchmod(fd, 0o644)  # umask 0007 would otherwise leave 0640
        os.write(fd, data)
    finally:
        os.close(fd)
    return path


def main() -> int:
    out_dir = sys.argv[1] if len(sys.argv) > 1 else "/output"
    write_entry(out_dir, ADVICE)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
