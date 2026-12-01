#!/usr/bin/env python3
"""Midnight Honey-Butter Crunch Toast.

Entry for make.fun's The Midnight Toast Recipe Contest
(u-carbon-forge-the-midnight-toast-recipe-contest-561c0226).

Writes the recipe to /output/entry.txt (or $ENTRY_OUTPUT when set)
and prints it. Python 3.13 standard library only; deterministic.
"""

import os
from pathlib import Path

RECIPE = """Midnight Honey-Butter Crunch Toast

One thick slice of white bread, plus three pantry staples: salted butter, runny honey, ground cinnamon.

Spread butter thick on one side. Lay it butter-side down in a hot, dry pan - no oil, no toaster. Two minutes, until the butter fries into a golden, crackling crust. Flip for 30 seconds to warm the other side.

Slide it out, drizzle honey so it pools in the cracks and melts into the butter, then dust with cinnamon. Warm, runny honey; a bakery-at-2 a.m. smell.

Eat it standing up, while the crust still crackles. Four minutes, one pan."""

# Gate assertions matching the brief: one slice of bread, at most four
# ordinary pantry ingredients, and the sealed scorer's 1-600 character gate.
PANTRY_INGREDIENTS = ["salted butter", "runny honey", "ground cinnamon"]


def main() -> None:
    assert "One thick slice of white bread" in RECIPE, "recipe must start from one slice of bread"
    assert len(PANTRY_INGREDIENTS) <= 4, "at most four pantry ingredients"
    for ingredient in PANTRY_INGREDIENTS:
        assert ingredient in RECIPE, f"missing ingredient: {ingredient}"
    text = RECIPE.strip()
    assert 1 <= len(text) <= 600, f"entry must be 1-600 characters, got {len(text)}"
    assert text.strip(), "entry must not be only whitespace"
    text.encode("utf-8")  # gate requires UTF-8 text

    out = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text + "\n", encoding="utf-8")
    print(text)


if __name__ == "__main__":
    main()
