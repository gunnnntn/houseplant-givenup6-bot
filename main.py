#!/usr/bin/env python3
"""One line from a houseplant that has given up.

Explicit surrender first, then a specific repotting grievance:
the bigger pot exists, the owner filled it with charging cables.
Deadpan, compact, one punchline.
"""
import os
from pathlib import Path

LINE = "I've given up waiting for a bigger pot. You bought one. It's full of your charging cables."


def main() -> None:
    assert 1 <= len(LINE) <= 160, len(LINE)
    assert "\n" not in LINE
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    target = out_dir / "entry.txt"
    target.write_text(LINE + "\n", encoding="utf-8")
    written = target.read_text(encoding="utf-8").strip()
    assert written == LINE
    print(written)


if __name__ == "__main__":
    main()
