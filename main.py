#!/usr/bin/env python3
"""Write one original office-life joke to /output/entry.txt.

Chosen from three angles: badge/security arithmetic (paired receipt
numbers, specific scene, evidence-to-verdict turn) over a recursive
meeting joke (familiar trope) and a stubborn-printer joke (familiar
premise). The badge line wins on originality and a surprising payoff.
"""

import os

JOKE = (
    "I badged into work 203 times this year and out only 198, "
    "so security now lists me as five employees still inside "
    "and the only one who ever escaped."
)


def main() -> None:
    assert 1 <= len(JOKE) <= 199, len(JOKE)
    assert JOKE.count(".") == 1 and JOKE.endswith(".")
    path = os.path.join("/output", "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(JOKE + "\n")


if __name__ == "__main__":
    main()
