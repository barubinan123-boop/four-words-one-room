#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes the final one-line entry (direct speech, at most 140 characters)
to /output/entry.txt.
"""

import os

ENTRY = (
    '"I already fed the dog \u2014 no, wait, I fed your dog, '
    "the one with the \u2014 the vet said three pills, "
    'I gave him, uh, all nine."'
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
