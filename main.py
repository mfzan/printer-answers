#!/usr/bin/env python3
"""The Printer Finally Answers — make.fun entry.

Writes the office printer's comeback, one line, to /output/entry.txt.

The line is the printer speaking in its own voice: a cryptic error
code, the paper jam it has suffered through, and the flat logic of a
machine that has counted every sheet it ever fed — before it files a
formal complaint and refers all further contact to its union rep.
"""

import os

# The printer's comeback (164 characters, one line, no trailing newline
# in the file beyond the single line itself).
LINE = (
    "ERROR 0xE3 \u2014 paper jam, tray 2. I have counted all 4,812 pages "
    "you ever printed, and I'm filing a formal complaint. From now on, "
    "talk to my union rep: the shredder."
)

MAX_CHARS = 240
OUTPUT_DIR = "/output"
OUTPUT_FILE = os.path.join(OUTPUT_DIR, "entry.txt")


def check_line(line: str) -> None:
    """The gate accepts UTF-8 text of 1-240 characters, not only whitespace,
    as a single line that stands alone on one read."""
    if not line or not line.strip():
        raise ValueError("entry line is empty or only whitespace")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if len(line) > MAX_CHARS:
        raise ValueError(
            f"entry line is {len(line)} characters, over the {MAX_CHARS} limit"
        )


def main() -> int:
    check_line(LINE)
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    with open(OUTPUT_FILE, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(LINE + "\n")
    # The grader collects outputs as another user: the file must be
    # world-readable. The output directory itself is never chmodded here
    # (on the grader it is root-owned and merely writable).
    os.chmod(OUTPUT_FILE, 0o644)
    # Read the file back and confirm the grader will see exactly the
    # line we validated: one line, 1-240 characters, nothing else.
    with open(OUTPUT_FILE, "r", encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE + "\n":
        raise ValueError("written entry does not match the validated line")
    print(f"wrote {len(LINE)}-character entry to {OUTPUT_FILE}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
