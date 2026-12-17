#!/usr/bin/env python3
"""Write the iced matcha latte recipe to /output/entry.txt.

Balanced cafe ratio in grams: 4 g ceremonial matcha whisked with
40 g water (1:10, at 75 C so it never turns bitter), layered over
180 g cold milk sweetened with 10 g honey and 140 g ice. Short,
exact, and followable at home with a scale and a whisk; the
spoon-layered pour keeps the green band clean until stirring.
"""

import os
from pathlib import Path

ENTRY = (
    "4 g ceremonial matcha, 40 g water, 180 g cold milk, "
    "10 g honey, 140 g ice.\n"
    "1. Sift matcha into a bowl. Add water at 75°C and whisk in "
    "fast W motions for 20 seconds, until glossy with fine foam "
    "and no lumps.\n"
    "2. Stir honey into milk in a tall glass, then add the ice.\n"
    "3. Pour matcha slowly over the back of a spoon so it layers "
    "on top; stir before drinking.\n"
    "Tip: keep matcha:water at 1:10 and never use boiling water — "
    "it makes ceremonial matcha bitter and dull.\n"
)


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= 500, len(text)
    for token in ("4 g ceremonial matcha", "40 g water",
                  "180 g cold milk", "10 g honey", "75°C", "1:10"):
        assert token in text, token
    directory = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    directory.mkdir(parents=True, exist_ok=True)
    for child in directory.iterdir():
        if child.is_file():
            child.unlink()
    target = directory / "entry.txt"
    target.write_text(ENTRY, encoding="utf-8")
    target.chmod(0o644)


if __name__ == "__main__":
    main()
