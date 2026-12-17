#!/usr/bin/env python3
"""Save the Burnt Rice: three-step rescue for the edible top layer.

Writes exactly three short English steps to /output/entry.txt
(UTF-8, 1-280 characters), per the competition RULES.
"""

import os

TEXT = (
    "1. Off heat, lid on, rest 5 min; never stir or scrape, smoke "
    "stays below. "
    "2. Spoon top layer into warm bowl, stopping 1 cm above crust; "
    "leave charred bits behind. "
    "3. Cover with damp towel 5 min to absorb burnt smell; "
    "gently fork-fluff so grains stay separate, never mushy."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
