#!/usr/bin/env python3
"""Unrepentant Cat — Sincerely Not Sorry: A Housecat's One-Line Apology.

Writes the housecat's single-sentence apology to /output/entry.txt.

The line was picked after drafting and scoring many candidates against the
published judge brief: it must sound like one sentence spoken by the cat,
show no genuine regret, stay firmly on the cat's side, rest on concrete
feline logic, and deliver the joke in its final words. The program is intentionally deterministic: the
sentence is fixed, so every run produces the same entry.
"""

import os
import sys

# The apology, exactly one sentence. The cat is sorry only that the coffee
# reached the keyboard first: the floor was the intended target, and the
# closing promise ("I never miss twice") makes the non-apology complete.
ENTRY = (
    "I am sorry the coffee reached your keyboard first; "
    "I was aiming for the floor, and I never miss twice."
)


def main() -> int:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
