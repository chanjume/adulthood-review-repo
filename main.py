"""Adulthood, Reviewed in One Sentence.

Writes a single one-sentence product review of being an adult to
/output/entry.txt. The entry must be 1-160 characters and at most
25 words, per the bounty rules.
"""

import os

ENTRY = (
    # One star, three adult truths: the milestone, the bill, the dead plant.
    "One star: adulthood arrived at 18, my electric bill came at 2 a.m., "
    "and Kevin the plant died in six months, would not recommend."
)


def main() -> None:
    assert 1 <= len(ENTRY) <= 160, f"entry length {len(ENTRY)} out of range"
    assert len(ENTRY.split()) <= 25, f"word count {len(ENTRY.split())} exceeds 25"
    assert ENTRY.strip() == ENTRY, "entry must not have leading/trailing whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
