"""Kitchen perfume inspired by La Vie Est Belle's public notes.

An original inspired-by blend, not the proprietary formula. The batch
is 100g so every amount is a whole gram a kitchen scale can weigh:
80g perfumer's alcohol plus 20g of cosmetic fragrance oils, grouped
top, heart and base exactly as the public notes are published.
"""

import os

TITLE = "La Vie Est Belle-inspired kitchen perfume (100g, original blend)"

# (note, grams) per layer; oils total 20g, alcohol 80g, batch 100g.
TOP = [("blackcurrant", 2), ("pear", 2)]
HEART = [("iris", 2), ("jasmine", 3), ("orange blossom", 2)]
BASE = [("praline", 3), ("vanilla", 3), ("patchouli", 1), ("tonka bean", 2)]
ALCOHOL_G = 80


def layer(name, notes):
    parts = ", ".join(f"{note} {grams}g" for note, grams in notes)
    return f"{name}: {parts}"


def ingredients():
    return (
        "Cosmetic fragrance oils \u2014 "
        + layer("top", TOP)
        + "; "
        + layer("heart", HEART)
        + "; "
        + layer("base", BASE)
        + f". Plus perfumer's alcohol {ALCOHOL_G}g."
    )


STEPS = [
    "1. Weigh 80g alcohol into a clean, dry glass bottle.",
    "2. Add the base oils, then heart, then top, swirling 30 seconds after each group.",
    "3. Cap tightly, label with the date, and macerate in a dark cupboard for 14 days, swirling gently once a day.",
    "4. Rest 2 days untouched, then pour into a spray bottle.",
    "Patch test: dab a little on your inner elbow, wait 24 hours, and do not wear it if your skin reacts.",
]


def recipe():
    return "\n".join([TITLE, ingredients()] + STEPS)


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(recipe())


if __name__ == "__main__":
    main()
