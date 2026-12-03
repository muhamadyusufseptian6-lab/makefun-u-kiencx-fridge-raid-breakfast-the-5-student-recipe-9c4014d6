#!/usr/bin/env python3
"""Fridge Raid Breakfast entry generator.

Writes one complete 10-minute, high-protein breakfast recipe to
/output/entry.txt (or $FRIDGE_OUTPUT_DIR/entry.txt for local testing).

Stdlib only, deterministic, exits 0. The recipe text below was composed
fresh in this session from the competition brief: one pan, a basic
student fridge (eggs, oats, yogurt, frozen veg), amounts for every
ingredient, steps in order, and an honest protein figure per serving.
"""

import os
import sys

ENTRY = (
    "The 8-Minute Cheesy Oat Scramble\n"
    "Oats, eggs and cheese in one pan: creamy in the middle, crispy at "
    "the edges, and it holds you till lunch.\n"
    "Serves 1 \u00b7 29g protein \u00b7 8 min\n"
    "Ingredients: 40g oats; 2 eggs; 30g grated cheddar; 60g frozen peas; "
    "2 tbsp Greek yogurt; 1 tsp butter; salt; black pepper.\n"
    "1. Melt the butter in a small pan over medium heat until it foams.\n"
    "2. Tip in the oats and peas, stir 1 min until the oats smell nutty.\n"
    "3. Beat the eggs with the yogurt and a pinch of salt, pour in, and "
    "stir slowly for 2 min until just set and creamy, never dry.\n"
    "4. Fold in the cheddar, kill the heat, and rest 1 min until it melts "
    "into ribbons.\n"
    "5. Eat straight from the pan, pepper on top, spoon in hand.\n"
    "Tip: pull it off the heat while it still looks slightly wet \u2014 the "
    "pan finishes the job, and dry scramble is the only way this fails.\n"
)


def main() -> int:
    out_dir = os.environ.get("FRIDGE_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    text = ENTRY
    if not (1 <= len(text) <= 1000):
        print(f"entry is {len(text)} chars, outside 1..1000", file=sys.stderr)
        return 1
    if not text.strip():
        print("entry is whitespace only", file=sys.stderr)
        return 1
    with open(path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(text)
    print(f"wrote {path} ({len(text)} chars)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
