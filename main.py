"""Kitchen candle: an inspired-by Mahogany Teakwood recipe.

Gate: /output/entry.txt, UTF-8, 1 to 1000 characters.
Judge order: fit, faithfulness to the public notes (rich mahogany,
black teakwood, dark oak, frosted lavender), weighable amounts
that add up, followable steps, burn-safety note. Original blend
from public notes only, never the proprietary formula.
"""

import os

ENTRY = """Mahogany Teakwood-inspired kitchen candle (original blend from the public notes: rich mahogany, black teakwood, dark oak, frosted lavender — not the proprietary formula).

Makes one 240 ml jar candle, 216 g total fill.
- 200 g soy-coconut wax
- 16 g fragrance oil (8% load): 6 g mahogany, 4 g black teakwood, 3 g dark oak, 3 g frosted lavender
- 1 cotton wick, CD-12 size, glued to the jar base and held centred with a wick bar

1. Melt the wax in a double boiler to 75°C; never melt over direct heat.
2. Take it off the heat, cool to 60°C, stir in the 16 g fragrance blend slowly for 2 minutes so it binds instead of pooling.
3. Pour at about 55°C in one steady stream. Tap the jar gently to release bubbles, then leave it untouched.
4. Cure 7 days minimum, 14 for the full wood-and-lavender throw; the lavender reads frosted and clean over the dark woods.

Burn safely: trim the wick to 5 mm before every burn, burn at most 4 hours at a time on a heatproof surface, and never leave it unattended."""


def main():
    assert 1 <= len(ENTRY) <= 1000, len(ENTRY)
    folder = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(folder, exist_ok=True)
    with open(os.path.join(folder, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY + "\n")
    print(f"{len(ENTRY)} characters")
    print(ENTRY)


if __name__ == "__main__":
    main()
