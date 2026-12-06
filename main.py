"""Indonesia in One Line.

Writes the entry to /output/entry.txt (or $MAKEFUN_OUTPUT_DIR/entry.txt).
Gate: one line, at most 280 characters. Basis: Promotes Indonesia through beaches, mountains, food and culture, and ends on a booking urge.
"""

import os

ENTRY = 'Indonesia is 17,000 islands where the coffee grows on volcanoes, the temples outnumber the traffic lights, and one sunset in Bali will ruin every other beach for you forever — book the flight before the secret gets out.'

assert ENTRY.strip() and "\n" not in ENTRY
assert ENTRY == ENTRY.strip()


def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(ENTRY)


if __name__ == "__main__":
    main()
