#!/usr/bin/env python3
"""Write the entry for make.fun bounty u-pangg7-the-best-advice-i-ever-got-358cefb0.

The entry is one sentence (145 characters) about the best advice the writer
ever received: a line from their grandma, recalled with the concrete habit
it still causes twenty years later. Before writing, the program checks the
text against the kit's gate itself: UTF-8, 1-200 characters, not only
whitespace, and a single sentence.
"""

import os

ENTRY = (
    "My grandma said never trust a man who won't eat the food he cooks "
    "for you, and twenty years later I still check the chef's plate "
    "before the menu."
)


def main() -> None:
    # Enforce the kit's gate before writing: 1-200 chars, not only
    # whitespace, exactly one sentence (a single terminal period).
    assert 1 <= len(ENTRY) <= 200, f"entry is {len(ENTRY)} chars"
    assert ENTRY.strip(), "entry must not be only whitespace"
    assert ENTRY.count(".") == 1 and ENTRY.endswith("."), "entry must be one sentence"
    os.makedirs("/output", exist_ok=True)
    # No trailing newline: the gate counts characters, so write exactly the text.
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
