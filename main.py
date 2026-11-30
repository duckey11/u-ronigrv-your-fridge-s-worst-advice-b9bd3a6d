#!/usr/bin/env python3
"""Write one line of terrible advice from a doorbell to /output/entry.txt.

Deterministic: no imports beyond the standard library, no network,
no randomness, no clock. The line is fixed text.
"""

import os

ENTRY = (
    "If someone knocks after midnight, just shout 'come in, the good "
    "silver's in the second drawer' and let me finally feel useful for once."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
