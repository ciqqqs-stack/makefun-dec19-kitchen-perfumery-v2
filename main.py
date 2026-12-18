#!/usr/bin/env python3
"""Write a beginner DIY perfume recipe inspired by Black Opium's public notes."""

import os

ENTRY = """Inspired by Black Opium, not its original formula. 20.00g batch (~23ml), 20% fragrance.
Weigh (0.01g scale) into glass: perfumer's alcohol 96% 16.00g; vanilla absolute 0.80g; coffee CO2 0.70g; jasmine absolute 0.50g; patchouli oil 0.50g; cedarwood oil 0.50g; orange blossom absolute/neroli 0.40g; pear accord 0.40g; pink pepper oil 0.20g. Total 20.00g.
Notes: pear+pink pepper top; jasmine+orange blossom white-flower heart; black coffee+vanilla warm base, grounded by patchouli+cedar.
Steps: 1 Add base oils, then florals, then pear/pink pepper. 2 Add alcohol, cap, swirl till dissolved. 3 Macerate cool/dark 3-4 weeks, swirl daily week 1, then weekly; test on paper. 4 Rest 48h, coffee-filter if cloudy, decant to dark spray, cure 1 more week.
Safety: obey supplier IFRA/skin limits; never apply oils neat. Patch-test 1 drop inside elbow, wait 24-48h; wash off/stop if burning/redness/itching. Avoid eyes, broken skin, children. Flammable: no flame/heat; store capped away from sun."""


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
