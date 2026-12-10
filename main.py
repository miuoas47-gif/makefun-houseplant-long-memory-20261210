#!/usr/bin/env python3
"""The Houseplant's Long Memory -- make.fun bounty entry (program/v1).

Writes one line: the note a neglected houseplant leaves for the person
who forgot to water it. Polite on the surface, cutting underneath,
one concrete detail of plant life, no explanation.
"""

import os
import sys

# The line. One sentence, one concrete plant detail (brown leaf tips),
# polite surface ("Thanks for the drought"), cutting underneath:
# the plant has turned neglect into a skill, and signed the damage.
LINE = (
    "Thanks for the drought \u2014 I\u2019ve learned to photosynthesize "
    "resentment, and the brown tips on my leaves are my signature."
)

MAX_CHARS = 180  # the line gate: a single line, well inside the limit


def validate(line: str) -> None:
    """Enforce the line gate before anything is written."""
    if not line:
        raise ValueError("line is empty")
    if "\n" in line or "\r" in line:
        raise ValueError("line must be a single line")
    if line != line.strip():
        raise ValueError("line must not start or end with whitespace")
    if len(line) > MAX_CHARS:
        raise ValueError(
            "line is %d chars, over the %d-char gate" % (len(line), MAX_CHARS)
        )
    if line[-1] not in ".!?":
        raise ValueError("line must end with terminal punctuation")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("line holds control characters")


def main() -> int:
    validate(LINE)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
