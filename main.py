"""Baccarat Rouge 540: Write the Home Recipe.

Writes one short DIY recipe recreating the Baccarat Rouge 540 scent at
home from its public notes, to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt when set). Stdlib only, deterministic.
"""

import os
from pathlib import Path

ENTRY = (
    "Baccarat Rouge 540 at home - an original inspired-by blend, "
    "not the commercial formula.\n"
    "\n"
    "You need: saffron threads, jasmine absolute, amberwood and "
    "ambergris accords, fir balsam, cedarwood, ambroxan, oakmoss "
    "absolute, perfumer's alcohol, a 30 ml amber glass bottle and "
    "pipettes. Find them at perfumery suppliers such as Perfumer's "
    "Apprentice, Creating Perfume or Eden Botanicals.\n"
    "\n"
    "Blend the concentrate (about 3 ml): fir balsam 8 drops, "
    "cedarwood 6, amberwood 6, ambroxan 4, oakmoss 2, ambergris "
    "accord 4, jasmine 4, saffron infusion 3. Add base notes first, "
    "then the heart, then the top; swirl after each addition.\n"
    "\n"
    "Dilute: top up with perfumer's alcohol to 30 ml, about 10% "
    "concentrate, for eau de parfum strength. Macerate 4 weeks in a "
    "cool, dark place, shaking gently twice a week.\n"
    "\n"
    "Wear: 2 sprays on pulse points; it blooms warm, sweet and "
    "woody. Store upright away from heat and light; use within a "
    "year. It is ready when the sharp alcohol edge has softened and "
    "the amber-saffron warmth leads."
)


def main() -> None:
    # Guard the sealed gate: entry must be 1-1000 UTF-8 characters.
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.strip():
        raise ValueError("entry text outside the 1-1000 character gate")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
