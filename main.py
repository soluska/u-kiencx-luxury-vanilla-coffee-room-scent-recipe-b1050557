#!/usr/bin/env python3
"""Write the Luxury Vanilla Coffee Room Scent Recipe entry text.

The recipe is a balanced vanilla-coffee simmer pot: exact quantities,
simple steps, and a scent description, for room scent only.
"""

from pathlib import Path

TEXT = (
    "Velvet Café Simmer Pot. In a small pan: 500 ml water, 2 tbsp lightly "
    "crushed coffee beans, 1 split vanilla pod (or 2 tsp extract, added off "
    "heat), 1 tsp cocoa, 1 cinnamon stick, 2 wide orange-peel strips, pinch "
    "of salt. Simmer on the lowest heat 20 minutes, never boiling; top up "
    "with hot water as needed. Strain, return liquid to pan on a warmer, or "
    "pour into a heatproof bowl. Aroma: warm vanilla first, soft roasted "
    "coffee beneath, a whisper of cocoa-orange — like a quiet hotel lounge. "
    "Room scent only; do not apply to skin."
)


def main() -> None:
    output = Path("/output/entry.txt")
    output.parent.mkdir(parents=True, exist_ok=True)
    output.write_text(TEXT, encoding="utf-8")


if __name__ == "__main__":
    main()
