#!/usr/bin/env python3
"""make.fun entry: One Perfect Dish: The Indonesian Recipe Bounty (u-rainaaprilia-one-perfect-dish-the-indonesian-recipe-c9fc5ad3).

Writes one text to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Stdlib only. Original work, MIT licensed.
"""
import os
import sys

ENTRY = 'Rendang Sapi Padang\nIngredients: 500 g beef chuck, cubed; 400 ml coconut milk; 2 stalks lemongrass, bruised; 3 kaffir lime leaves; 2 bay leaves; 1 piece galangal; 3 tbsp chili paste; 5 shallots, 3 garlic cloves, 1 tsp turmeric, 1 tsp ginger, blended; salt and sugar to taste.\nSteps: 1. Blend shallots, garlic, turmeric, ginger and chili into a paste. 2. Simmer the paste in coconut milk with lemongrass, lime leaves, bay and galangal until fragrant, 5 minutes. 3. Add the beef, stir to coat, then cook on low heat, stirring occasionally, for 2.5-3 hours until the sauce thickens, darkens and the oil separates. 4. Season with salt and a pinch of sugar. Serve with steamed rice: the meat should be dark, tender and coated in a dry, caramelised spice crust.'
LIMIT = 1000

TARGET = os.path.join(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"), "entry.txt")


def gate(text):
    if not text.strip():
        raise SystemExit("gate: blank entry refused")
    if text != text.strip():
        raise SystemExit("gate: leading/trailing whitespace refused")
    if len(text) > LIMIT:
        raise SystemExit("gate: over the char limit: %d > %d" % (len(text), LIMIT))
    if "\r" in text:
        raise SystemExit("gate: carriage return refused")
    pass  # multi-line recipe allowed
    return text


def emit():
    out_dir = os.path.dirname(TARGET)
    os.makedirs(out_dir, exist_ok=True)
    tmp = TARGET + ".tmp"
    with open(tmp, "w", encoding="utf-8") as fh:
        fh.write(gate(ENTRY))
    os.replace(tmp, TARGET)


def confirm():
    with open(TARGET, encoding="utf-8") as fh:
        landed = fh.read()
    assert landed == ENTRY, "confirm: file differs from ENTRY"
    sys.stderr.write("sealed %d/%d chars\n" % (len(landed), LIMIT))


if __name__ == "__main__":
    emit()
    confirm()
