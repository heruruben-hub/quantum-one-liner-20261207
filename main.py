#!/usr/bin/env python3
"""Quantum One-Liner Sprint entry.

Writes a single-line quantum-comedy entry to entry.txt inside the
output directory named by MAKEFUN_OUTPUT_DIR (default: /output).
"""

import os
import sys
from pathlib import Path

ENTRY = (
    "As a quantum computer, I tried every answer at once "
    "— and in every universe, your boss still wanted it in Excel."
)


def main() -> int:
    if not 1 <= len(ENTRY) <= 280:
        print(f"Entry must be 1-280 characters, got {len(ENTRY)}.", file=sys.stderr)
        return 1
    if "\n" in ENTRY or "\r" in ENTRY:
        print("Entry must be exactly one line.", file=sys.stderr)
        return 1

    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    output_path = output_dir / "entry.txt"
    output_path.write_text(ENTRY + "\n", encoding="utf-8")
    print(f"Wrote {len(ENTRY)} characters to {output_path}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
