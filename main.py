#!/usr/bin/env python3
"""The Funniest Lazy One-Liner.

Contest u-pad1221-the-funniest-lazy-one-liner-f1153ad7.
Writes one line, at most 200 characters: a joke about being lazy.

Candidates (one line each):
1. I'm not lazy — I'm on energy-saving mode, and the battery is at 2%.
2. My idea of exercise is reaching for the remote without getting up.
3. I once stayed on the couch so long the delivery driver started leaving food at my feet like I was a monument.
4. I put 'do nothing' on my to-do list just so I could feel accomplished.
5. I'm so lazy I let my phone die rather than walk three steps to the charger.

PICK: #3 — the image escalates: couch, then the driver, then being
treated as a monument. Original, visual, and specific. ~118 chars.

Revision (round 2): cut "once" and made it "my food" — the line is now
present-tense personal ("I stayed...") instead of anecdotal, and lands
one beat faster. Final: ~119 chars, under 200.
"""

import os

ENTRY = "I stayed on the couch so long the delivery driver started leaving my food at my feet, like I was a monument."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"Wrote {len(ENTRY)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
