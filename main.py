"""Santal 33 at the Kitchen Table: a beginner's DIY perfume recipe.

Writes one short recipe (1-1000 chars) to /output/entry.txt and prints it.
Python 3.13 stdlib only.
"""

import os

RECIPE = (
    "Santal 33 at the Kitchen Table - a beginner's 100 g batch.\n"
    "\n"
    "Blend (grams, total 100 g): perfumer's alcohol 72, sandalwood oil 8, "
    "cedarwood oil 4, iris butter 3, leather accord 3, violet leaf absolute 2, "
    "cardamom oil 2, ambroxan 2, papyrus oil 2, glycerin 2.\n"
    "\n"
    "Sandalwood leads, iris and leather warm the heart, cardamom lifts the "
    "top, violet and papyrus dry it down.\n"
    "\n"
    "Method: 1) Warm the iris butter until liquid. 2) Add all oils to the "
    "alcohol in a clean glass bottle and shake 30 seconds. 3) Macerate in a "
    "cool, dark cupboard for 4 weeks, shaking gently once a week. "
    "4) Filter through a coffee filter, rest 48 hours, then decant into a "
    "spray bottle.\n"
    "\n"
    "Patch test first: dab one drop on your inner forearm and wait 24 hours "
    "before wider use. Keep away from eyes and flames. Store the finished "
    "spray away from light; use within 6 months."
)


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(RECIPE)
    print(RECIPE)
    print()
    print("chars:", len(RECIPE))


if __name__ == "__main__":
    main()
