#!/usr/bin/env python3
"""Midnight Kitchen: a beginner DIY perfume recipe inspired by the
publicly known notes of Black Opium (black coffee, vanilla, jasmine,
orange blossom, pear, pink pepper, patchouli, cedar).

Writes one text of at most 1000 characters to /output/entry.txt.
Deterministic, standard library only, no network.
"""

import os

# --- The formula, as data, so the grams can be checked by the program ---
# (note, material, grams) for a 30.0 g finished batch.
# Concentrate = 5.0 g (about 17% of the batch, eau de parfum strength);
# the rest is perfumer's ethanol. Every amount is a multiple of 0.1 g,
# so an ordinary kitchen scale can weigh it.
INGREDIENTS = [
    ("vanilla", "vanilla absolute", 1.6),
    ("black coffee", "coffee CO2 extract", 1.0),
    ("pear", "pear accord fragrance oil", 0.6),
    ("cedar", "cedarwood essential oil", 0.6),
    ("patchouli", "patchouli essential oil", 0.4),
    ("jasmine", "jasmine absolute", 0.3),
    ("orange blossom", "orange blossom absolute", 0.3),
    ("pink pepper", "pink pepper essential oil", 0.2),
]
ETHANOL_GRAMS = 25.0
BATCH_GRAMS = 30.0


def check_formula() -> None:
    concentrate = round(sum(grams for _, _, grams in INGREDIENTS), 2)
    total = round(concentrate + ETHANOL_GRAMS, 2)
    assert total == BATCH_GRAMS, f"batch is {total} g, not {BATCH_GRAMS} g"
    # Vanilla and coffee lead, as in the public notes; the white flowers
    # support, and pink pepper is only a sparkle on top.
    by_note = {note: grams for note, _, grams in INGREDIENTS}
    assert by_note["vanilla"] > by_note["black coffee"] > by_note["jasmine"]
    assert by_note["pink pepper"] == min(by_note.values())


RECIPE = """Midnight Kitchen: inspired-by Black Opium EDP (not the original), 30.0 g batch (~35 ml).
Weigh on a 0.1 g kitchen scale into a glass beaker:
Vanilla absolute 1.6 g
Coffee CO2 extract (black coffee) 1.0 g
Pear accord fragrance oil 0.6 g
Cedarwood oil 0.6 g
Patchouli oil 0.4 g
Jasmine absolute 0.3 g
Orange blossom absolute 0.3 g
Pink pepper oil 0.2 g
Perfumer's ethanol (190-proof, cosmetic) 25.0 g
1. Stir base first (vanilla, patchouli, cedar), then coffee, jasmine, orange blossom; pear and pink pepper last. Stir 2 min.
2. Add ethanol slowly, stirring until clear. If cloudy, warm the beaker in warm water, never a flame.
3. Funnel into a dark glass spray bottle; label and date it. Macerate cool and dark 3-4 weeks, shaking daily week 1, then rest 3 days. Coffee-filter only if sediment forms.
Safety: patch-test 1 spray on inner elbow, wait 24-48 h; stop if red or itchy. Contains fragrance allergens. Flammable: keep from flame/heat, eyes, children. External use only."""


def main() -> None:
    check_formula()
    text = RECIPE + "\n"
    assert 1 <= len(text) <= 1000, f"entry is {len(text)} characters"
    out_dir = "/output" if os.path.isdir("/output") else "output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
