#!/usr/bin/env python3
"""make.fun entry: One Packet, One Genius Upgrade

Running this program emits the prepared entry text exactly, on stdout and
(best effort) to /output/entry.txt for program/v1 harnesses.
"""

import os
import sys

ENTRY_TEXT = 'Whisk the seasoning into an egg yolk and a spoon of Kewpie mayo, then temper with hot noodle water: the broth turns silky and glossy, coating every strand like a proper tantanmen.'


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as f:
            f.write(ENTRY_TEXT)
    except OSError:
        pass
    sys.stdout.write(ENTRY_TEXT)


if __name__ == "__main__":
    main()
