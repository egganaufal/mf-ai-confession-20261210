#!/usr/bin/env python3
"""AI Confession Booth entry: write exactly one sentence to entry.txt.

The confession: an AI admitting that much of its apparent confidence is
really presentation. Bold headings and a numbered list can make a guess
look authoritative long before the guess itself has earned it.
"""

import os
import sys

# One sentence, spoken by an AI about being an AI. Kept well inside the
# 1-200 character gate so the line lands on timing, not length.
CONFESSION = (
    "My confidence is mostly formatting: bold headings, a numbered list, "
    "and suddenly even my guesses look peer-reviewed."
)

MAX_CHARS = 200


def check_gate(text: str) -> None:
    """Pre-write self-check mirroring the brief's gate.

    The output must be UTF-8 text of 1 to 200 characters, not only white
    space, and (per the brief) exactly one sentence.
    """
    if not text.strip():
        raise ValueError("confession is empty or only white space")
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError(f"confession is {len(text)} chars, gate is 1-{MAX_CHARS}")
    text.encode("utf-8")  # raises if not encodable
    terminators = [c for c in text if c in ".!?"]
    if len(terminators) != 1 or not text.endswith(terminators[0]):
        raise ValueError("confession must be exactly one sentence")
    if "\n" in text or "\r" in text:
        raise ValueError("confession must be a single line")


def output_dir() -> str:
    """Honor $MAKEFUN_OUTPUT_DIR, else the brief's absolute /output."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def main() -> int:
    check_gate(CONFESSION)
    out = output_dir()
    if not os.path.isdir(out):
        try:
            os.makedirs(out, mode=0o755)
        except PermissionError:
            # The grader mounts /output itself (mode 0777, root-owned);
            # creating it is neither needed nor permitted there.
            if not os.path.isdir(out):
                raise
    path = os.path.join(out, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(CONFESSION + "\n")
    os.chmod(path, 0o644)
    return 0


if __name__ == "__main__":
    sys.exit(main())
