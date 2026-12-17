"""A tiny Python program that writes a short original Libre-inspired DIY perfume recipe in grams, with mixing, maceration and a patch-test note, to /output/entry.txt.

The competition gate reads /output/entry.txt and requires UTF-8 text of
1 to 800 characters. This program writes exactly that text there,
creating the output directory first when it does not exist yet.
"""

import os

TEXT = "Libre-Inspired Perfume (10g bottle, original take)\nWeigh into dark glass: perfumer's alcohol 8.05g; lavender oil 0.45g, mandarin oil 0.30g, blackcurrant bud absolute 0.05g, petitgrain oil 0.15g, neroli (orange blossom) oil 0.25g, jasmine absolute 0.20g, vanilla absolute 0.15g, cedarwood oil 0.15g, ambrette (musk) oil 0.20g, ambroxan (ambergris-style) 0.05g.\n1. Add base (vanilla, cedar, ambrette, ambroxan), heart (neroli, jasmine, half the lavender), top (mandarin, blackcurrant, petitgrain, rest of lavender); pour alcohol over.\n2. Cap, roll 30 seconds, label the date.\n3. Macerate 14 days in a dark cupboard, roll daily, till citrus softens, lavender turns creamy. Rest 2 days; decant to a 10ml sprayer, leaving sediment.\nSafety: patch-test inside the elbow, wait 24 hours, skip if red or itchy."


def main() -> None:
    assert TEXT == TEXT.strip()
    assert 1 <= len(TEXT) <= 800, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(TEXT)


if __name__ == "__main__":
    main()
