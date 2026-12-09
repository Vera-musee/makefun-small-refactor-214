#!/usr/bin/env python3
"""Write a one-line commit message to <output_dir>/entry.txt.

Competition: "Small Refactor, 214 Files, One Line" (make.fun).
Standard library only, deterministic, no network, no randomness.
"""

import os
from pathlib import Path

LINE = "small refactor: touched 214 files, changed almost nothing"


def main() -> None:
    # Sealed-gate guard: UTF-8 text, 1-140 chars, one line, not blank.
    assert 1 <= len(LINE) <= 140, "line must be 1-140 characters"
    assert "\n" not in LINE and LINE.strip(), "line must be a single non-blank line"
    output_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    entry_path = output_dir / "entry.txt"
    entry_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
