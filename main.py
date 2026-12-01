#!/usr/bin/env python3
"""One-Line Tech Roast — @syukuran entry.

Writes one roast line to /output/entry.txt.
Deterministic: no clock, no network, no randomness, no secrets.
Run: python3 main.py  (Python 3.13)

The joke turns the AI itself into the punchline: it apologises for the
mistake — the classic LLM apology loop — then repeats the very same
mistake, only now dressed up with hallucinated citations. A different
angle from the password-themed entries: the target is the model that
says sorry and learns nothing.
"""
import os

# The line is built in two beats: the setup (the apology loop) and the
# twist (the hallucinated citations that dress the repeat up as truth).
# Splitting them keeps the joke's turn visible in the code.
SETUP = "The AI apologised for its mistake, then made it again"
TWIST = " \u2014 with citations this time."
LINE = SETUP + TWIST

MAX_LINE_CHARS = 160

if (
    len(LINE) < 1
    or len(LINE) > MAX_LINE_CHARS
    or LINE.strip() == ""
    or "\n" in LINE
):
    raise SystemExit(
        f"entry line must be one non-blank line of 1-{MAX_LINE_CHARS} "
        f"characters, got {len(LINE)}"
    )

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(LINE)
