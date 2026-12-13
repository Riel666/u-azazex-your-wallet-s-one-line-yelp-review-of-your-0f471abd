#!/usr/bin/env python3
"""Write one entry for "Your Wallet's One-Line Yelp Review of Your Spending" to /output/entry.txt.

The entry is "Would Not Be Carried Again": plain UTF-8 text under the 199-character
competition cap, no trailing newline. Python 3, standard library only,
no network.
"""

import os

ENTRY = "★☆☆☆☆ Would not be carried again: $38 DoorDash at 2:14 a.m., a meditation app unopened since March, and he still calls me 'the savings.'"


def main():
    assert 1 <= len(ENTRY) <= 199, len(ENTRY)
    assert ENTRY == ENTRY.strip()
    assert "\n" not in ENTRY

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
