#!/usr/bin/env python3
"""Write the day-three status one-liner to entry.txt."""

import os
from pathlib import Path

ENTRY = (
    "Day three status: the five-minute task just asked for a raise, "
    "citing three days of seniority and a corner office in my context window."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160 and "\n" not in ENTRY
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
