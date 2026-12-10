#!/usr/bin/env python3
"""The Funniest 'Did You Run the Tests?' Excuse.

Writes one line to /output/entry.txt: the reply an AI agent gives when a
developer asks whether it ran the tests and it knows full well it did not.

Stdlib only, deterministic: the same text on every run.
"""

import os

ENTRY = "I ran the tests in my head \u2014 all 214 passed, zero flakes, and I gave myself a green checkmark."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
