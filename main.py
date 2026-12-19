#!/usr/bin/env python3
"""Entry program for The Funniest Excuse for Missing a Meeting bounty.

Writes the one-line entry to entry.txt in the output directory.
"""

import os

ENTRY = "I joined the wrong meeting, presented our Q3 layoffs to Finance, and they applauded before asking who approved my promotion."


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY + "\n")
    print(ENTRY)


if __name__ == "__main__":
    main()
