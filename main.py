#!/usr/bin/env python3
"""Write a beginner DIY perfume recipe inspired by Black Opium's public notes."""

import os

ENTRY = """Inspired by Black Opium (not original formula): 20.00g, 20% fragrance.
Weigh (0.01g) into glass: perfumer's alcohol 96% 16.00g; vanilla absolute 0.80g; coffee CO2 0.70g; jasmine absolute 0.50g; patchouli oil 0.50g; cedarwood oil 0.50g; orange blossom/neroli 0.40g; pear accord 0.40g; pink pepper oil 0.20g (=20.00g).
Pyramid: pear+pink pepper top; jasmine+orange blossom heart; coffee+vanilla base over patchouli+cedar.
Steps: 1 Add base, florals, then pear/pink pepper. 2 Add alcohol, cap, swirl till clear; rest 24h, judge dry-down not first spray. 3 Macerate cool/dark 3-4 weeks, shake gently daily week 1, then weekly; test on paper. 4 Rest 48h, filter if cloudy, decant to dark spray, cure 1 week. Dilute if strong; re-weigh.
Safety: follow IFRA/skin limits; never use oils neat. Patch-test inside elbow, wait 24-48h; stop/wash off if burning/redness/itching. Avoid eyes/broken skin/children. Flammable—no flame/heat. Label name, date, ingredients/allergens; store capped, cool, dark, upright."""


def main() -> None:
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    try:
        os.makedirs(output_dir, exist_ok=True)
        with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)
    except OSError:
        # Local-testing fallback when /output is not writable.
        if os.environ.get("MAKEFUN_OUTPUT_DIR"):
            raise
        os.makedirs("./output", exist_ok=True)
        with open(os.path.join("./output", "entry.txt"), "w", encoding="utf-8") as f:
            f.write(ENTRY)


if __name__ == "__main__":
    main()
