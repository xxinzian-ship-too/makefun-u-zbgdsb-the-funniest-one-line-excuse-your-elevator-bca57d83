"""Elevator excuse in a single line; entry.txt when an output dir is set."""

import os
from pathlib import Path

LINE = (
    "I stopped between floors 4 and 5 because someone pressed every button, "
    "then acted surprised, and frankly I needed a moment to process that."
)


def output_dir() -> Path | None:
    chosen = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if chosen:
        return Path(chosen)
    fallback = Path("/output")
    return fallback if fallback.is_dir() else None


def main() -> None:
    target = output_dir()
    if target is None:
        print(LINE)
        return
    target.mkdir(parents=True, exist_ok=True)
    (target / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
