#!/usr/bin/env python3
"""Fridge Raid Breakfast — "Green Gold Fridge Pan".

A 10-minute, high-protein student breakfast built from fridge leftovers:
cold leftover rice, eggs, frozen peas and cheddar, finished with a yogurt
dollop and chilli flakes. One pan, one hob, no fancy kit.

When run, this program writes the complete recipe to /output/entry.txt
(1-1000 UTF-8 characters, as the bounty gate requires).
"""

from pathlib import Path

RECIPE = """Green Gold Fridge Pan — the 10-minute student breakfast that eats your leftovers
Serves 1 · 10 minutes · ~24 g protein · about $1.60

Ingredients:
- 1 cup cooked leftover rice (cold is best)
- 2 eggs, beaten with a pinch of salt
- 1/2 cup frozen peas
- 1/4 cup grated cheddar
- 1 tbsp plain yogurt
- 1 tsp oil, chilli flakes, black pepper

Steps:
1. Heat the oil in one pan over medium-high. Tip in the rice, press it flat and leave it 3 minutes until the bottom crisps.
2. Scatter the peas over the rice and cook 1 minute until they turn bright green.
3. Push everything to one side, pour in the eggs and scramble for 1 minute, then fold the eggs through the rice.
4. Turn off the heat, stir in the cheddar until it melts into the rice, and season with pepper.
5. Slide onto a plate, dollop the yogurt on top and dust with chilli flakes. Eat straight from the pan if you are late."""

OUTPUT_PATH = Path("/output/entry.txt")


def write_entry(text: str, path: Path = OUTPUT_PATH) -> int:
    """Write the recipe text to path, creating its directory if needed."""
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    return len(text)


def main() -> None:
    chars = write_entry(RECIPE)
    print(f"Wrote {chars} characters to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
