#!/usr/bin/env python3
"""make.fun entry: Hot Take (u-pucuys-hot-take-adf310bb).

Writes one unhedged sentence -- the chosen hot take on AI coding agents --
to the absolute path /output/entry.txt and asserts the gate:
UTF-8 text of 1 to 199 characters, not only whitespace.
"""

import os

ENTRY = (
    "AI coding agents didn't make senior engineers faster \u2014 "
    "they let junior engineers ship senior-sized messes at senior speed."
)


def main() -> None:
    text = ENTRY.strip()
    # Gate assertion, per RULES.txt: 1-199 characters, not only whitespace.
    # The em dash counts as one character; length is measured in characters,
    # not bytes, matching the gate's UTF-8 text check.
    assert 1 <= len(text) <= 199, f"entry length {len(text)} outside 1-199"
    assert text.strip(), "entry must not be only whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"wrote /output/entry.txt ({len(text)} chars)")


if __name__ == "__main__":
    main()
