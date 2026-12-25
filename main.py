"""One-line recipe for the perfect bowl of ramen.

Angles drafted:
1. Eight-hour pork broth, miso, chilli oil, ninety-second noodles.
2. Rich broth, springy noodles, soft egg, black garlic oil on top.
3. Simmer, whisk, boil briefly, top generously, finish with aroma oil.
4. Tonkotsu patience plus miso depth plus a spoon of mayu.
5. The bowl they remember: long broth, short noodle cook, bold finish.

Winner: angle 1 expanded into a real recipe. Specific times and
ingredients make it cookable, and the closing claim earns its place.
"""

import os
from pathlib import Path

# Revised: "a spoon of" before the black garlic oil gives the
# finish a measure a cook can actually follow.
ENTRY = "Simmer pork bones, ginger and garlic 8 hours, whisk in miso, sesame paste and chilli oil, cook fresh alkaline noodles 90 seconds, top with chashu, ajitama egg and spring onion, and finish with a spoon of black garlic oil — that is the bowl they remember."


def main() -> None:
    assert len(ENTRY) <= 400, "entry must be at most 400 characters"
    assert "\n" not in ENTRY, "entry must be one line"
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)
    print(f"characters: {len(ENTRY)}")


if __name__ == "__main__":
    main()
