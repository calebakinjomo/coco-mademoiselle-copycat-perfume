#!/usr/bin/env python3
"""DIY Coco Mademoiselle copycat perfume recipe.

Writes one beginner-friendly copycat recipe line (198 chars) to
/output/entry.txt. The recipe layers the public Coco Mademoiselle
notes top -> heart -> base, in drops a beginner can count at home.
The fresh twist: canned lychee syrup stands in for lychee oil, which is
hard to find, and the 31 drops in 30 ml of vodka land near a light
eau de toilette strength, so nothing here needs lab gear or a long rest.
"""

import os

ENTRY = (
    "DIY Mademoiselle: 1) 30ml vodka + 6 drops bergamot, 5 Sicilian orange; "
    "2) 4 May rose, 4 jasmine, 1 tsp lychee syrup; "
    "3) 3 patchouli, 2 vetiver, 3 vanilla, 4 white musk; "
    "shake, rest overnight, spray."
)


def main():
    """Write the recipe to /output/entry.txt (no trailing newline).

    Writes to a temp file in /output first, then atomically renames it
    into place, so a crash mid-write can never leave a partial entry.
    """
    os.makedirs("/output", exist_ok=True)
    tmp_path = "/output/.entry.txt.tmp"
    with open(tmp_path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
        f.flush()
        os.fsync(f.fileno())
    os.replace(tmp_path, "/output/entry.txt")


if __name__ == "__main__":
    main()
