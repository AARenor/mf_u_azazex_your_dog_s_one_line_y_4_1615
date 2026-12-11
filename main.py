#!/usr/bin/env python3
"""Write a one-line Yelp-style review from a dog's point of view."""

import os
import sys
from pathlib import Path

TEXT = 'One star. He says "just a minute" to the kettle and to his dog. I am that dog. Nine years later, still a minute.'

MIN_LENGTH = 1
MAX_LENGTH = 280


def main() -> None:
    assert MIN_LENGTH <= len(TEXT) <= MAX_LENGTH
    output_dir = Path(
        os.environ.get("MAKEFUN_OUTPUT_DIR")
        or os.environ.get("OUTPUT_DIR")
        or "/output"
    )
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(TEXT, encoding="utf-8")
    print(len(TEXT), file=sys.stderr)


if __name__ == "__main__":
    main()
