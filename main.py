#!/usr/bin/env python3
"""Write the Kitchen Perfumery inspired-by Black Opium recipe entry.

The recipe is a single text of at most 1000 characters. Gram check:
fragrance materials 1.2 + 2.0 + 1.5 + 1.2 + 0.4 + 0.6 + 0.4 + 0.6 = 7.9 g,
plus 22.1 g alcohol = 30.0 g total. Neat aromatics are about 2.77 g
(the 10% dilutions contribute one tenth of their weighed grams),
so the finished perfume is roughly 9% strength.
"""

import os

ENTRY = (
    "Inspired-by, not a dupe: Black Opium coffee-vanilla. Makes 30.0g "
    "(~35ml), ~9% strength. Weigh (0.1g scale) into clean glass: "
    "vanillin 1.2g; coffee absolute 10% 2.0g; jasmine absolute 10% 1.5g; "
    "orange blossom absolute 10% 1.2g; pear ester (ethyl "
    "2,4-decadienoate) 10% 0.4g; pink pepper oil 10% 0.6g; patchouli "
    "oil 0.4g; cedarwood Atlas oil 0.6g. (10%=pre-diluted in alcohol; "
    "rest neat.) Add perfumer's alcohol/190-proof ethanol 22.1g. Swirl "
    "in lukewarm water bath till vanillin dissolves; never "
    "flame\u2014flammable, keep from eyes/children. Cap, label, macerate "
    "dark/cool 3 weeks, shake gently daily week 1, rest 1 more week; "
    "coffee-filter only if cloudy. Patch-test 1 spray inner elbow, wait "
    "48h; avoid broken skin and pregnancy, stop if itching/redness, "
    "follow suppliers' safety/IFRA guidance. Spray pulse points: "
    "pear/pink-pepper sparkle, jasmine/orange blossom, then coffee, "
    "vanilla, patchouli, cedar. Expect a few hours' wear. Darker: "
    "+0.5g coffee 10%, -0.5g alcohol."
)


def main() -> None:
    # Gate guard: the sealed scorer accepts 1..1000 UTF-8 characters.
    if not 1 <= len(ENTRY) <= 1000:
        raise ValueError(f"entry must be 1..1000 characters, got {len(ENTRY)}")
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
