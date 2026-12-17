#!/usr/bin/env python3
"""Velvet Espresso Simmer: a luxury vanilla-coffee room scent recipe.

Writes one short English recipe (under 800 characters) to
/output/entry.txt. Ordinary kitchen ingredients only, exact
quantities, room scent only: no skin application, no flammable
solvents (the carrier is plain water).
"""
import os

ENTRY = """Velvet Espresso Simmer — vanilla-coffee room scent
750 ml water; 18 g whole coffee beans, cracked not ground (round, not bitter); 1 vanilla pod split+scraped, all in; 1 tsp cocoa nibs; 2 orange-peel strips, no pith; 1 cardamom pod, cracked; 1 cinnamon stick (5 cm); 1 tsp dark brown sugar; pinch salt.
1) Dry-toast beans+nibs, medium heat, 90 sec, shaking, until glossy, not smoking.
2) Add all else; just to a simmer, then gentlest uncovered simmer 12 min. Never boil: it bitters coffee, drives off vanilla.
3) Rest 5 min. Refresh once: +250 ml hot water, simmer 5 min; discard after a day.
Scent: orange-cardamom sparkle over warm vanilla, settling into toasted coffee/cocoa—a quiet patisserie at dawn. Room only: never drink/on skin; never leave simmering unattended; keep from children/pets.
"""


def main() -> None:
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
