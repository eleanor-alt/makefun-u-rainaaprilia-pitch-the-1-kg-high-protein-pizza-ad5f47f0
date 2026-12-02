#!/usr/bin/env python3
"""Pitch the 1 kg High-Protein Pizza (make.fun entry).

Writes the entry pitch to /output/entry.txt
(or $MAKEFUN_OUTPUT_DIR/entry.txt when set).
Standard library only; deterministic.
"""

import os
import sys

ENTRY_TEXT = (
    "One kilo of pizza, 120 grams of protein, zero guilt. "
    "Blitz 500 g chicken breast into a thin crust and bake it crisp, "
    "spread 200 g passata, then 150 g low-fat mozzarella that still pulls "
    "a proper stretch, plus turkey pepperoni, mushrooms and red onion. "
    "Twenty minutes at 220\u00b0C and you are slicing a whole kilo that eats "
    "like a cheat meal and works like a meal plan. "
    "Bake it tonight \u2014 your gains will send a thank-you card."
)

MIN_CHARS = 1
MAX_CHARS = 600


def main() -> int:
    text = ENTRY_TEXT
    if not (MIN_CHARS <= len(text) <= MAX_CHARS):
        print(
            "entry text is %d chars, outside the 1-600 gate" % len(text),
            file=sys.stderr,
        )
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")

    data = text.encode("utf-8")
    with open(out_path, "wb") as f:
        f.write(data)

    # Read-back verification: the written file must be byte-identical.
    with open(out_path, "rb") as f:
        written = f.read()
    if written != data:
        print("read-back verification failed: entry.txt differs", file=sys.stderr)
        return 1

    print("wrote %d bytes (%d chars) to %s" % (len(data), len(text), out_path))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
