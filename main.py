#!/usr/bin/env python3
"""Golden Crumb Donuts - make.fun entry for "Donut Duel: The 1 kg
High-Protein Recipe".

Prints one complete, original donut recipe for 1 kg of high-protein
flour and writes the same text to entry.txt in the output folder
(MAKEFUN_OUTPUT_DIR, default /output). The recipe is 988 characters,
inside the competition gate of 1 to 1000 characters.

Model-free and fully deterministic: the same text, byte for byte, on
every run. No wall clock, no randomness, no network, no API keys.

Recipe math, checked for 1 kg of flour: dough 1826 g (1000 flour +
11 yeast + 120 sugar + 150 eggs + 450 milk + 80 butter + 15 salt),
about 30 rings of 60 g. Hydration 60% (450 ml milk + 150 g eggs
over 1000 g flour); yeast 1.1%, salt 1.5%, sugar 12%, butter 8%.
"""

import os
import pathlib
import sys

RECIPE = """Golden Crumb Donuts - 1 kg High-Protein Flour

Dough, 30 rings of 60 g: 1000 g high-protein flour, 11 g instant yeast, 120 g sugar, 3 eggs (150 g), 450 ml warm milk, 80 g soft butter, 15 g salt.

1. Bloom: stir yeast and a spoon of sugar into the milk at 38C; rest 10 min until foamy.
2. Knead flour, sugar, salt, eggs and yeast milk 8 min; add butter, knead 7 min more until smooth, stretchy, windowpane-ready.
3. Rise: cover, 60-90 min warm, until doubled.
4. Shape: roll 1.5 cm thick, cut rings, rest 30-40 min until puffy.
5. Fry: oil 175C, 60-90 seconds a side until golden; drain on a rack.

Glaze A, vanilla: 200 g icing sugar, 3 tbsp milk, 1 tsp vanilla; dip warm donuts. Glaze B, chocolate: 150 g dark chocolate melted with 30 g butter; dip, let set.

Tips: 1) Hold oil at 175C, fry 3-4 at a time: crisp outside, never greasy. 2) Prove fully - a gentle poke springs back slowly - or rings will not rise. 3) Glaze warm, cool on a rack unstacked: crumb stays pillowy-soft two days."""


def main(argv):
    """Write the recipe to entry.txt and print it; --help prints usage."""
    if "--help" in argv or "-h" in argv:
        print("Usage: python3 main.py [--help]")
        print("Prints the Golden Crumb donut recipe and writes it to")
        print("entry.txt in MAKEFUN_OUTPUT_DIR (default /output).")
        return 0
    text = RECIPE + "\n"
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(text, encoding="utf-8")
    sys.stdout.write(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv[1:]))
