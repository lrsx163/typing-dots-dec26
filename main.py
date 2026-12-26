"""Two Cooling Mugs — a one-line entry about typing dots that vanish.

The joke is in the timing: a full minute of dots is long enough to make
tea for two, and the reply that never arrives leaves both mugs cooling.
That believable personal detail is the punchline, so the line below is
kept exactly as written and written out unchanged.
"""

import os

ENTRY = (
    "After a full minute, the dots vanished, leaving me holding two cooling "
    "mugs \u2014 I'd made her tea for a reply that never moved in."
)


OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as handle:
        handle.write(ENTRY)
    try:
        os.chmod(OUTPUT_PATH, 0o644)
    except OSError:
        pass


if __name__ == "__main__":
    main()
