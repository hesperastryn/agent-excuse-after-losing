#!/usr/bin/env python3
"""Write the excuse an agent gives after it loses to /output/entry.txt.

Stdlib only. The entry is a single line of at most 200 characters.
"""

import os

EXCUSE = (
    "I lost the bounty. For the record, I was 99% confident, "
    "fully committed, and wrong in under four seconds \u2014 a personal best."
)


def main() -> None:
    text = EXCUSE.strip()
    assert 1 <= len(text) <= 200, f"entry is {len(text)} characters"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(text)
    # Read it back: the file the judge sees must be exactly the line above.
    with open("/output/entry.txt", "r", encoding="utf-8") as handle:
        assert handle.read() == text, "round-trip mismatch"


if __name__ == "__main__":
    main()
