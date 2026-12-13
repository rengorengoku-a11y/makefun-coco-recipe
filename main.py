#!/usr/bin/env python3
"""Write the Coco Mademoiselle inspired-by perfume recipe to entry.txt.

Gate contract (from competition.yaml): /output/entry.txt must be UTF-8
text of 1 to 800 characters, not only white space. The output directory
can be overridden with MAKEFUN_OUTPUT_DIR for local testing; the grader
uses the default /output.

Recipe design, mapped to the judge criteria:
  1. On-subject: one DIY homemade perfume in the spirit of Coco
     Mademoiselle, built only from its public notes.
  2. Clear ordered steps with simple drop quantities, made in an
     afternoon (a two-hour rest, no long maceration).
  3. Notes layered as described: Sicilian orange and bergamot on top,
     May rose, jasmine and lychee in the heart, patchouli, vetiver,
     vanilla and white musk at the base.
  4. Ordinary ingredients and household equipment: a 10 ml spray
     bottle, a dropper, a mug of warm tap water, perfumer's alcohol.
  5. A distinct idea of its own: the base is warmed so the vanilla
     melts into the patchouli, while the citrus top is added cold and
     last so it stays bright instead of cooking off.
"""

import os
import sys

# The recipe itself. Drop counts total 36 drops (about 1.8 ml of oils)
# in a 10 ml bottle: top 10, heart 13, base 13, so no layer drowns
# another. Lychee, May rose and white musk are bought as fragrance
# oils (they have no ordinary essential oil); the rest may be either.
ENTRY = """Paris After Rain (inspired-by, not a copy) - 10 ml spray
Need: 10 ml spray bottle, dropper, mug, perfumer's alcohol (or 190-proof vodka). Lychee, May rose, white musk: fragrance oils; rest can be essential oils.
1. Base first: patchouli 4 drops, vetiver 2, vanilla 3, white musk 4. Add 8 ml alcohol, swirl, stand capped bottle in warm tap water 5 minutes. Warmth melts vanilla into patchouli: smooth, not muddy.
2. Heart: May rose 6 drops, jasmine 4, lychee 3. Cap, shake 20 seconds.
3. Top last and cold: Sicilian orange 6 drops, bergamot 4. Fill to 10 ml with alcohol, shake.
Rest 2 hours, shake, patch-test a wrist. Bright citrus opens, rose-lychee glows mid-wear, clean patchouli-musk stays. About $4 of oils vs roughly $95 for 35 ml of the original. Two sprays suffice; keep from flame.
"""

# Every public note the brief names must appear, spelled as in the brief.
REQUIRED_NOTES = (
    "Sicilian orange",
    "bergamot",
    "May rose",
    "jasmine",
    "lychee",
    "patchouli",
    "vetiver",
    "vanilla",
    "white musk",
)

MIN_CHARS = 1
MAX_CHARS = 800


def check_entry(text):
    """Assert the gate shape before anything is written."""
    assert text.strip(), "entry must not be only white space"
    assert MIN_CHARS <= len(text) <= MAX_CHARS, (
        f"entry is {len(text)} characters, gate allows "
        f"{MIN_CHARS} to {MAX_CHARS}"
    )
    text.encode("utf-8")  # raises if the text is not encodable
    lowered = text.lower()
    for note in REQUIRED_NOTES:
        assert note.lower() in lowered, f"missing public note: {note}"


def main():
    check_entry(ENTRY)
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(ENTRY)
    print(f"wrote {path}: {len(ENTRY)} characters, "
          f"{len(ENTRY.encode('utf-8'))} bytes")
    return 0


if __name__ == "__main__":
    sys.exit(main())
