#!/usr/bin/env python3
"""Weekend, Rescheduled — one line about deploying on a Friday.

Writes the entry line to $MAKEFUN_OUTPUT_DIR/entry.txt when that
environment variable is set, otherwise to /output/entry.txt.
Run with --verify to validate the line against the gate rules
(UTF-8 text, 1 to 140 characters, not only white space, one line)
without writing anything.
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "Deploying on Friday means your weekend plans now include the "
    "incident channel, a rollback, and pretending you meant to learn that."
)

MAX_CHARS = 140


def validate(text: str) -> list[str]:
    """Return a list of gate violations; empty means the entry is valid."""
    problems = []
    if not text.strip():
        problems.append("entry is empty or only white space")
    if len(text) < 1:
        problems.append("entry is shorter than 1 character")
    if len(text) > MAX_CHARS:
        problems.append(f"entry is {len(text)} characters, over the {MAX_CHARS} cap")
    if "\n" in text or "\r" in text:
        problems.append("entry is not a single line")
    try:
        text.encode("utf-8")
    except UnicodeEncodeError:
        problems.append("entry is not encodable as UTF-8")
    return problems


def output_path() -> Path:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if out_dir:
        return Path(out_dir) / "entry.txt"
    return Path("/output/entry.txt")


def main(argv: list[str]) -> int:
    unknown = [arg for arg in argv if arg != "--verify"]
    if unknown:
        print(f"unknown argument(s): {' '.join(unknown)}", file=sys.stderr)
        print("usage: main.py [--verify]", file=sys.stderr)
        return 2
    problems = validate(ENTRY)
    if problems:
        for problem in problems:
            print(f"invalid entry: {problem}", file=sys.stderr)
        return 1
    if "--verify" in argv:
        print(f"ok: {len(ENTRY)} characters, within the {MAX_CHARS}-character gate")
        print(ENTRY)
        return 0
    path = output_path()
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
