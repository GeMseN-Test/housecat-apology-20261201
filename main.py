#!/usr/bin/env python3
"""Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes one single sentence -- the housecat's shameless apology after
knocking a full cup of coffee onto a keyboard, with no genuine regret
anywhere in it -- to /output/entry.txt.

The program is deterministic: every run writes the exact same bytes.
The line is 124 characters, inside the gate (1-200) and in the
55-80% sweet spot for one-liners.
"""
import os
from pathlib import Path

LINE = "Sorry, the cup was parked in my sunbeam, the keyboard was warm, and the coffee clearly preferred my side of the desk anyway."

def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    path = out_dir / "entry.txt"
    path.write_text(LINE, encoding="utf-8")
    os.chmod(path, 0o644)

if __name__ == "__main__":
    main()
