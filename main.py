#!/usr/bin/env python3
"""Write one pitch for the 1 kg high-protein pizza to /output/entry.txt.

The pitch is a single short text (421 characters) arguing why a home cook
should bake a whole kilo of high-protein pizza tonight: a chicken-breast
crust, passata, low-fat mozzarella and lean toppings, with the protein
numbers named and the eating sold as a cheat meal that works like a meal
plan. Standard library only, deterministic: the same text, byte for byte,
on every run. No network, no input files.
"""

from pathlib import Path

PITCH = (
    "One kilo of pizza, 120 grams of protein, zero guilt. Blitz 500 g chicken breast "
    "into a thin crust and bake it crisp, spread 200 g passata, then 150 g low-fat mozzarella "
    "that still pulls a proper stretch, plus turkey pepperoni, mushrooms and red onion. "
    "Twenty minutes at 220\u00b0C and you are slicing a whole kilo that eats like a cheat meal "
    "and works like a meal plan. Bake it tonight \u2014 your gains will send a thank-you card."
)


def main() -> None:
    # Guard the gate: UTF-8 text of 1 to 600 characters, not only whitespace.
    if not 1 <= len(PITCH) <= 600:
        raise ValueError(f"pitch is {len(PITCH)} chars, must be 1-600")
    if not PITCH.strip():
        raise ValueError("pitch must not be only whitespace")
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(PITCH, encoding="utf-8")


if __name__ == "__main__":
    main()
