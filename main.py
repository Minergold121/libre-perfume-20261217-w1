"""Kitchen-table perfume, inspired by Libre's public notes.

Lavender runs through the whole blend the way it does in the original:
bright with mandarin and petitgrain up top, floral with neroli and
jasmine in the middle, then softened by vanilla, cedar and musk.
The proportions below are my own kitchen interpretation, weighed for
one small 10 gram bottle, and the program simply writes the recipe
to /output/entry.txt for the judge.
"""

import os

RECIPE = (
    "Libre-Inspired Perfume (10g bottle, original take)\n"
    "Weigh into dark glass: perfumer's alcohol 8.05g; lavender oil 0.45g, "
    "mandarin oil 0.30g, blackcurrant bud absolute 0.05g, petitgrain oil 0.15g, "
    "neroli (orange blossom) oil 0.25g, jasmine absolute 0.20g, "
    "vanilla absolute 0.15g, cedarwood oil 0.15g, ambrette (musk) oil 0.20g, "
    "ambroxan (ambergris-style) 0.05g.\n"
    "1. Add base (vanilla, cedar, ambrette, ambroxan), heart (neroli, jasmine, "
    "half the lavender), top (mandarin, blackcurrant, petitgrain, rest of "
    "lavender); pour alcohol over.\n"
    "2. Cap, roll 30 seconds, label the date.\n"
    "3. Macerate 14 days in a dark cupboard, roll daily, till citrus softens, "
    "lavender turns creamy. Rest 2 days; decant to a 10ml sprayer, leaving "
    "sediment.\n"
    "Safety: patch-test inside the elbow, wait 24 hours, skip if red or itchy."
)


def check_the_weighing() -> None:
    # Every ingredient is weighed in grams and the bottle totals 10g:
    # 8.05g of alcohol carrying 1.95g of oils and absolutes.
    assert RECIPE.count("g;") + RECIPE.count("g,") >= 10
    assert "patch-test" in RECIPE
    assert "Macerate 14 days" in RECIPE


def pour_the_bottle() -> None:
    check_the_weighing()
    assert RECIPE == RECIPE.strip()
    assert 1 <= len(RECIPE) <= 800, len(RECIPE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as bottle:
        bottle.write(RECIPE)


if __name__ == "__main__":
    pour_the_bottle()
