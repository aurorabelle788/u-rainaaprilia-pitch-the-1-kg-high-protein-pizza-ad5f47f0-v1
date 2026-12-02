#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza.

Writes one short pitch to /output/entry.txt (1-600 chars).
Stdlib only.
"""

import os

PITCH = (
    "One kilo of pizza, over 140 g of protein \u2014 and it still tastes like "
    "pizza night, not penance. The dough is 250 g of Greek yogurt kneaded into "
    "250 g of flour, so it bakes up chewy with a golden, tangy crust. A thick "
    "layer of tomato sauce, 200 g of mozzarella that bubbles and browns, 150 g "
    "of smoky grilled chicken and 30 g of parmesan carry the protein. Twenty "
    "minutes in a 220 \u00b0C home oven, one tray, shop-bought ingredients, no "
    "protein powder anywhere. Slice it, share it, and finish a whole kilo "
    "knowing every bite earned its place."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PITCH)


if __name__ == "__main__":
    main()
