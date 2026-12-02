#!/usr/bin/env python3
"""Late Line, Big Laugh — writes one funny late-to-work excuse."""

import os

LINE = "Sorry I'm late - my neighbour's parrot learned my alarm and kept hitting snooze for me."

def main():
    # Gate: one line, 1-140 characters, not only whitespace.
    assert 1 <= len(LINE) <= 140 and LINE.strip(), "entry line out of gate"
    assert "\n" not in LINE, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
