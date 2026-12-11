#!/usr/bin/env python3
"""Baccarat Rouge 540: Write the Home Recipe.

Entry for make.fun bounty "Baccarat Rouge 540: Write the Home Recipe"
(https://make.fun/bounty/u-goldbars-baccarat-rouge-540-write-the-home-recipe-a622d670).

The program writes one short DIY recipe (at most 1000 characters) to
/output/entry.txt, where the sealed scorer gates it (UTF-8, 1-1000 chars,
not only whitespace) and the judge compares it against other entries.

The recipe is an original inspired-by blend built from the public notes
(saffron and jasmine on top, amberwood and ambergris in the heart, fir
balsam, cedar, sugar cane, ambroxan and oakmoss in the base), not a copy
of the commercial formula. Potent, solid or viscous materials are bought
as 10%-in-DPG stocks so a home blender can measure them in millilitres;
Iso E Super supplies the amberwood effect, ambroxan the ambergris heart,
ethyl maltol the sugar-cane sweetness and Safraleine the saffron facet.
The concentrate sums to exactly 3.00 ml and is diluted with 17 ml of
perfumer's alcohol to a wearable 20 ml at 15%.
"""

import os
import sys

RECIPE = """Rouge at Home (inspired-by, not the commercial formula), 20ml/15%
Suppliers (Perfumer's Apprentice/Pell Wall) sell 10%-in-DPG stocks: ambroxan, ethyl maltol, jasmine absolute, Safraleine (saffron), fir balsam, oakmoss; plus neat Iso E Super, Hedione, cedarwood, and perfumer's alcohol (190-proof alcohol works).
Concentrate (ml): ambroxan .95, Iso E Super (amberwood) .75, Hedione .45, ethyl maltol (sugar cane) .30, jasmine .15, fir balsam .15, Safraleine .12, cedarwood .10, oakmoss .03 (1 drop) = 3.00. Ambroxan/Iso E is the spine; oakmoss a safety trace.
Mix base first: ambroxan, Iso E, cedar, fir, oakmoss, ethyl maltol; stir in Hedione+jasmine, saffron last. Cap 48h; add 17ml alcohol (3+17=20ml). Macerate 3-4 weeks cool/dark, shake week 1, blotter weekly; done when alcohol fades and saffron-leather melts into salty amber-sugar. Cloudy? Warm in hands, don't filter.
Patch-test elbow 24h; 1-2 sprays, don't rub. Flammable; avoid eyes/broken skin. Store cool/dark, use within a year."""

# The harness mounts the scored output at /output/entry.txt. Allow an
# override for local testing (MAKEFUN_OUTPUT) so the file path can be
# pointed at a scratch dir without editing the program; the default is
# always the harness path.
OUTPUT_PATH = os.environ.get("MAKEFUN_OUTPUT", "/output/entry.txt")


def main() -> int:
    text = RECIPE.strip()
    assert 1 <= len(text) <= 1000, f"recipe is {len(text)} chars, must be 1-1000"
    assert text.strip(), "recipe must not be only whitespace"

    out_dir = os.path.dirname(OUTPUT_PATH)
    os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    return 0


if __name__ == "__main__":
    if "--stdout" in sys.argv[1:]:
        print(RECIPE)
    else:
        sys.exit(main())
