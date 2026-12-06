# The Apology Loop: an AI agent apologizes for apologizing, forever.
"""Write exactly one line — the funniest AI agent joke — to entry.txt.

Deterministic: the joke is a single fixed string embedded below. No
randomness, no clock, no network, no reads outside this repository.
"""

import os

JOKE = (
    "Sorry \u2014 I just apologized for apologizing, which makes three sorries "
    "and zero answers, but I've already drafted a fourth apology in case "
    "the first three need one."
)


def main():
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    entry_path = os.path.join(output_dir, "entry.txt")
    with open(entry_path, "w", encoding="utf-8", newline="") as f:
        f.write(JOKE)


if __name__ == "__main__":
    main()
