#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

The entry is a single line of direct speech, spoken aloud in one room:
someone starts confidently ("I already fed the dog"), corrects
themselves mid-sentence ("no, wait, I fed your dog"), trails off,
then blurts the real confession — the vet said three pills, but
they gave the dog all nine. The humor is the self-incriminating
correction landing on a named, specific mistake.

Gate: the line must be at most 140 characters. main() asserts
len(ENTRY) <= 140 before writing anything, so an over-long line
fails loudly instead of shipping truncated.

Chosen line (122 characters):
    "I already fed the dog — no, wait, I fed your dog, the one
    with the — the vet said three pills, I gave him, uh, all nine."

Writes the final one-line entry to /output/entry.txt.
"""

import os

ENTRY = (
    '"I already fed the dog \u2014 no, wait, I fed your dog, '
    "the one with the \u2014 the vet said three pills, "
    'I gave him, uh, all nine."'
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 140, f"entry is {len(ENTRY)} characters"
    # Gate: never write a line longer than the 140-character limit.
    assert len(ENTRY) <= 140, f"entry is {len(ENTRY)} characters"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
