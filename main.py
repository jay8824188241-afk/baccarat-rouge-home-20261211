#!/usr/bin/env python3
"""Write a home-perfumer recipe; the checks mirror the entry gate."""
import sys
from pathlib import Path

TITLE = "Rouge at Home: Saffron-Amber Extrait"

# Measured as a 2.00 ml concentrate, then diluted to a 10 ml extrait.
RECIPE_LINES = (
    "Rouge at Home (original inspired-by extrait, 10 ml)",
    "Need: 10 ml amber spray bottle, pipettes, perfumer's alcohol, and the materials below from a perfumery supplier. Spine: saffron over radiant amberwood/ambroxan, dried by balsam and cedar.",
    "Concentrate (2.00 ml): ambroxan 10% 0.70 ml (ambergris effect), amberwood accord 0.45, jasmine sambac 10% 0.25, saffron tincture 10% 0.15, fir balsam 0.15, Atlas cedar 0.12, ethyl maltol 10% 0.13 (sugar-cane sweetness), oakmoss 10% 0.05.",
    "Mix base first (ambroxan, amberwood, balsam, cedar, oakmoss), then ethyl maltol, jasmine, and saffron last; swirl 1 minute. Add 8.00 ml perfumer's alcohol for 20% strength, cap, and shake.",
    "Macerate 14 days cool and dark, shaking daily for week 1. Settled when saffron is warm, not medicinal, and sweet amber lasts evenly; if sharp, rest 7 more days.",
    "Wear 1-2 sprays on pulse points; do not rub. Patch-test; avoid broken skin, eyes and flames. Store upright, dark, below 25C; use within 12 months.",
)


def build_entry() -> str:
    text = "\n".join(RECIPE_LINES) + "\n"
    if not text.strip():
        raise ValueError("entry is blank")
    if not 1 <= len(text) <= 1000:
        raise ValueError(f"entry length {len(text)} outside 1-1000")
    return text


def main(argv: list[str]) -> int:
    destination = Path(argv[1]) if len(argv) > 1 else Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(build_entry(), encoding="utf-8", newline="\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
