#!/usr/bin/env python3
"""Write one funny, believable excuse for being late to /output/entry.txt.

The joke turns on honesty: traffic gets acquitted in the first clause,
the speaker confesses in the second, and the bed wins the negotiation.
Deterministic, standard library only. The line is 98 characters,
comfortably inside the 1-140 character gate.
"""
import os
from pathlib import Path

LINE = (
    "Sorry I'm late — traffic was fine, I was the delay. "
    "My bed negotiated five more minutes and won."
)


def main() -> None:
    assert 1 <= len(LINE) <= 140, len(LINE)
    assert LINE.strip()
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
