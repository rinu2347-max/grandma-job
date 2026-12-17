#!/usr/bin/env python3
"""Grandma Job: one-line bounty entry."""

import os
from pathlib import Path

ENTRY = 'Grandma, I teach computers to do the boring paperwork so people can go home earlier and eat your cooking.'


def main() -> None:
    """Print the entry and save it for the grader."""
    print(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
