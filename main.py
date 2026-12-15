#!/usr/bin/env python3
"""5 A.M. alarm clock text-off, rewritten by hand."""
import os
from pathlib import Path

TEXT = (
    "It is 5 A.M. and I have done my one job beautifully; the "
    "snooze button is now in a committed relationship with your thumb."
)


def main():
    assert TEXT.startswith("It is 5 A.M.")
    assert "snooze button" in TEXT
    assert "\n" not in TEXT and len(TEXT) < 200
    folder = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    folder.mkdir(parents=True, exist_ok=True)
    (folder / "entry.txt").write_text(TEXT + "\n", encoding="utf-8")
    print(TEXT)


if __name__ == "__main__":
    main()
