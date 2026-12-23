"""One-line elevator excuse entry; writes entry.txt for the judge."""

import os

TEXT = "I stopped between floors 4 and 5 because someone pressed every button, then acted surprised, and frankly I needed a moment to process that."


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir and os.path.isdir("/output"):
        out_dir = "/output"
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
        with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(TEXT + "\n")
    else:
        print(TEXT)


if __name__ == "__main__":
    main()
