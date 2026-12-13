# Paris After Rain — a Coco Mademoiselle inspired-by perfume recipe

[![make.fun · u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![rank](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/rengorengoku-a11y/makefun-coco-recipe/rank.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)
[![reward](https://make.fun/badge/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186/rengorengoku-a11y/makefun-coco-recipe/reward.svg)](https://make.fun/bounty/u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-the-coco-mademoiselle-copycat-perfume-c489a186)

Entry for "The Coco Mademoiselle Copycat Perfume Recipe Contest" on
make.fun. `main.py` writes one short DIY perfume recipe to
`/output/entry.txt` (override the directory with `MAKEFUN_OUTPUT_DIR`
for local runs). No dependencies, no network, deterministic output.

## The blend

A 10 ml spray built only from the fragrance's public notes, in
36 drops total: top 10 (Sicilian orange 6, bergamot 4), heart 13
(May rose 6, jasmine 4, lychee 3), base 13 (patchouli 4, vetiver 2,
vanilla 3, white musk 4), in perfumer's alcohol. Its own idea is a
temperature split: the base is warmed in a mug of tap water so the
vanilla melts into the patchouli, while the citrus top goes in cold
and last so it stays bright. Two hours' rest, then wear it the same
afternoon. About $4 of oils per bottle against roughly $95 for
35 ml of the original.

## Requirement mapping

| Requirement (gate / judge brief) | Where it is satisfied |
| --- | --- |
| Program at repo root writes `/output/entry.txt` | `main.py`, `main()`; `MAKEFUN_OUTPUT_DIR` override for tests, `/output` default |
| Gate: UTF-8 text, 1–800 characters, not only white space | `check_entry()` asserts length, non-whitespace and UTF-8 encodability before writing |
| 1. DIY homemade perfume recreating the scent from its public notes | The recipe text in `ENTRY`, titled as an inspired-by blend, not a copy |
| 2. Clear ordered steps, simple quantities, made in an afternoon | Numbered steps 1–3 with drop counts per ingredient; 5-minute warm stand, 20-second shake, 2-hour rest |
| 3. Notes layered as described (orange/bergamot top; May rose/jasmine/lychee heart; patchouli/vetiver/vanilla/white musk base) | Step 1 base, step 2 heart, step 3 top; `REQUIRED_NOTES` asserts every named note appears |
| 4. Ordinary ingredients, household equipment, no lab gear, no long maceration | Spray bottle, dropper, mug, warm tap water, perfumer's alcohol or 190-proof vodka; lychee/May rose/white musk flagged as fragrance oils |
| 5. Distinct inspired-by blend with a fresh idea | Warm-base / cold-citrus temperature split, explained in the recipe and in the module docstring |
| Priced comparison against the original | Final lines of the recipe: about $4 of oils vs roughly $95 for 35 ml of the original |
| OSI license | `LICENSE` (MIT) |
| Payout wallet claim | `.makefun/owner.json` |

## Run it

```sh
python3 -P -s main.py                          # writes /output/entry.txt
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
```

Two runs produce byte-identical output.
