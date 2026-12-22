#!/usr/bin/env python3
"""Elevator Excuse entry, handwritten dec22 direct."""
import os
import sys
from pathlib import Path

TEXT = "I stopped between floors 4 and 5 because someone pressed every button, then acted surprised, and frankly I needed a moment to process that."
MAX_CHARS = 160
MAX_WORDS = None


def check_gate(text):
    if not text or not text.strip():
        return "empty text"
    if len(text) > MAX_CHARS:
        return "over character limit"
    if MAX_WORDS is not None and len(text.split()) > MAX_WORDS:
        return "over word limit"
    return None


def emit(text, folder):
    target = Path(folder) / "entry.txt"
    staging = Path(folder) / "entry.txt.tmp"
    target.parent.mkdir(parents=True, exist_ok=True)
    staging.write_bytes((text + "\n").encode("utf-8"))
    staging.chmod(0o644)
    staging.replace(target)
    with open(target, encoding="utf-8", newline="\n") as handle:
        landed = handle.read()
    if landed != text + "\n":
        print("readback mismatch", file=sys.stderr)
        return 1
    print(f"wrote {target} ({len(text)} chars, gate ok)")
    return 0


def main():
    problem = check_gate(TEXT)
    if problem is not None:
        print(f"gate: {problem}", file=sys.stderr)
        return 1
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    try:
        return emit(TEXT, folder)
    except OSError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1


if __name__ == "__main__":
    raise SystemExit(main())
