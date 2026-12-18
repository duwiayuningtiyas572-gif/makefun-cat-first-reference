#!/usr/bin/env python3
"""Write one cat out-of-office auto-reply line to entry.txt."""

import os
from pathlib import Path

LINE = (
    "My human is on vacation until Monday without my permission, "
    "so I have listed him for adoption and your email is his first reference."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
