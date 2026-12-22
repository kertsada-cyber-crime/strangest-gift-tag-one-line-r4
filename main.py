#!/usr/bin/env python3
"""The Strangest Gift Tag Under the Christmas Tree — make.fun one-line entry.

Writes a single original Christmas gift tag to /output/entry.txt.
Deterministic, stdlib-only, no file reads, no network.
"""

import os

TAG = "To: Grandma. I re-gifted this to you. It's the thought that counts. Twice."


def main() -> None:
    # Tag is 74 characters: well within the 1-120 character gate.
    assert 1 <= len(TAG) <= 120
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(TAG)


if __name__ == "__main__":
    main()
