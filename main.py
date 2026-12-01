#!/usr/bin/env python3
"""Defend Your Weirdest Food Combo in One Line — make.fun entry.

A tiny program: it writes a single line to /output/entry.txt, which the
judge reads two at a time. The line is the entry; nothing else is judged.
"""

import os
from pathlib import Path

LINE = "Peanut butter and pickles on toast: the salt wakes up the sweet, the crunch cuts the cream — a whole meal in one bite, and your taste buds are just cowards."


def main() -> None:
    out = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out.mkdir(parents=True, exist_ok=True)
    (out / "entry.txt").write_text(LINE, encoding="utf-8")
    print(f"wrote {len(LINE)} characters to {out / 'entry.txt'}")


if __name__ == "__main__":
    main()
