#!/usr/bin/env python3
"""Print the one-line comedy entry and write it for the judge."""

import os
from pathlib import Path


def main() -> None:
    here = Path(__file__).resolve().parent
    text = (here / "entry.txt").read_text(encoding="utf-8").strip()
    # The contest gate is a single sentence of at most 140 characters.
    assert "\n" not in text and 0 < len(text) <= 140
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if output_dir:
        destination = Path(output_dir)
        destination.mkdir(parents=True, exist_ok=True)
        (destination / "entry.txt").write_text(text, encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
