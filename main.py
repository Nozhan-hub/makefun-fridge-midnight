#!/usr/bin/env python3
"""Deliver the one-liner for the make.fun 'Fridge at Midnight' bounty.

The bounty asks for the funniest single sentence, at most 280
characters, about opening the fridge at midnight. The joke here is
the self-deception everyone recognises: you claim you only came for
water, and the leftover cake silently testifies otherwise. This
program validates the line against the bounty rules (one sentence,
within the cap) and writes it out for the grader.
"""

import os
import sys

# The entry line. Keep the wording exact: the pause before "really"
# is where the punchline lands.
LINE = (
    "I opened the fridge at midnight just for water, and the leftover "
    "cake looked at me like a witness who knew exactly why I was "
    "really there."
)

MAX_CHARS = 280
ENTRY_NAME = "entry.txt"


def output_folder() -> str:
    """Where the grader expects the entry; overridable for local runs."""
    return os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"


def check_line(line: str) -> None:
    """Refuse anything that breaks the one-sentence / 280-char rules."""
    if not line.strip():
        raise SystemExit("line must not be empty")
    if len(line) > MAX_CHARS:
        raise SystemExit(
            f"line is {len(line)} characters; the bounty allows {MAX_CHARS}"
        )
    # One sentence: a single terminal period and no internal breaks.
    if line.count(".") != 1 or not line.endswith("."):
        raise SystemExit("line must be exactly one sentence ending in '.'")
    if "\n" in line:
        raise SystemExit("line must not contain line breaks")


def deliver() -> str:
    """Write the line into the output folder; return its path."""
    check_line(LINE)
    folder = output_folder()
    os.makedirs(folder, exist_ok=True)
    target = os.path.join(folder, ENTRY_NAME)
    with open(target, "w", encoding="utf-8") as handle:
        handle.write(LINE)
    return target


def verify_written(path: str) -> None:
    """Read the delivered file back and confirm nothing was mangled."""
    with open(path, encoding="utf-8") as handle:
        written = handle.read()
    if written != LINE:
        raise SystemExit(f"{path} does not match the entry line")
    check_line(written)


def main() -> int:
    target = deliver()
    verify_written(target)
    print(f"entry ready: {target} ({len(LINE)} characters)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
