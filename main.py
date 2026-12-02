#!/usr/bin/env python3
"""The Seriously Upgraded Fried Rice Recipe — make.fun program/v1 entry.

Writes one complete fried rice recipe as text to /output/entry.txt:
exact amounts for sauce, protein, vegetables, egg and aromatics;
step-by-step cooking with times and heat levels; two variation ideas;
and three tips for grains that stay separate, smoky and never soggy.

Gate: UTF-8 text of 1 to 1000 characters, not only whitespace.
No network, no randomness, no dependencies: the text is fixed, so every
run writes the same valid entry.
"""

import os
import sys

RECIPE = """UPGRADED FRIED RICE — serves 2, 15 min.
RICE: 400g day-old jasmine rice, cold.
SAUCE: 1 tbsp soy, 1 tbsp kecap manis, 1 tsp miso, 1 tsp vinegar, 1 tsp sesame oil, ½ tsp sugar, pinch pepper.
PROTEIN: 150g chicken thigh, 1cm dice, 1 tsp soy, 1 tsp cornflour.
VEG: 80g peas, 1 carrot, 2 spring onions.
EGG: 2 eggs beaten with salt.
AROMATICS: 3 garlic, 1 tbsp ginger, 1 chilli, 3 tbsp shallots.
1. Wok HIGH 2 min till smoking, 1 tbsp oil.
2. Chicken one layer 2 min, toss 1 min, remove.
3. Egg 30 sec, scramble, remove.
4. Aromatics 30 sec; veg 1 min.
5. Rice in, press flat, char 1 min, toss twice.
6. Sauce round edge, toss 1 min. Chicken + egg back, 30 sec. Off heat, fold in shallots + onions.
VARIATIONS: (1) Prawn-pineapple: 150g prawns + 100g pineapple at step 5. (2) Smoky shiitake: 200g shiitake, 1 tsp smoked paprika.
TIPS: (1) Day-old rice only; fresh clumps. (2) Don't crowd the wok; small batches crisp, big ones steam. (3) Sauce on the hot edge, never on rice — it caramelises, not soaks."""


def validate(text: str) -> bool:
    """Gate: 1-1000 characters, not only whitespace."""
    return 1 <= len(text) <= 1000 and bool(text.strip())


def main() -> int:
    if not validate(RECIPE):
        print(f"ERROR: recipe is {len(RECIPE)} chars, outside 1-1000", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(RECIPE)
    print(f"Wrote {path} ({len(RECIPE)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
