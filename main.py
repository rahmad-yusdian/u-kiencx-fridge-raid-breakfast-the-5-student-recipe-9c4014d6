#!/usr/bin/env python3
"""Fridge Raid Breakfast: The $5 Student Recipe Contest.

Writes one complete 10-minute, high-protein breakfast recipe
to /output/entry.txt (1-1000 chars, UTF-8). Deterministic:
same output on every run, no network, no secrets, no input files.
"""

import os

RECIPE = """THE GOLDEN FRIDGE-RAID SCRAMBLE - 10 minutes, one pan, ~28g protein

Ingredients (1 serving):
- 2 eggs
- 3 tbsp rolled oats
- 3 tbsp Greek yogurt
- 1 slice bread, torn into chunks
- A handful of frozen mixed veg
- A small handful of grated cheese
- Butter or oil, salt, pepper, chilli flakes

1. Melt butter in a pan over medium heat; tip in the frozen veg and fry 2 minutes until hot.
2. Whisk the eggs with the yogurt, oats, salt and pepper until smooth.
3. Pour the egg mix over the veg, scatter the bread chunks on top, and cook 2 minutes, stirring gently.
4. Sprinkle over the cheese, cover with a plate for 1 minute until melted and the eggs are just set.
5. Slide onto a plate, dust with chilli flakes, and eat straight away.

Why it works: the oats and yogurt make the eggs thick and creamy, the bread soaks up the eggy edges like a crouton, and the cheese pulls it all together - a full, salty, satisfying breakfast from whatever the fridge had left."""


def main():
    # The gate: /output/entry.txt must be UTF-8 text of 1 to 1000
    # characters, not only white space. Refuse to write an invalid
    # recipe rather than submitting one the scorer would mark 0.
    text = RECIPE.strip("\n")
    assert text.strip(), "recipe is empty"
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, must be 1-1000"
    text.encode("utf-8")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(text + "\n")
    os.chmod(path, 0o644)
    print(f"Wrote {len(text)} characters to {path}")


if __name__ == "__main__":
    main()
