"""Empty Mug, 3 PM: one text, 160 characters.

Writes a single text message from an empty desk mug begging its owner
for an afternoon refill, to /output/entry.txt.
"""

import os

TEXT = (
    "we need to talk. it's 3pm, you left me empty on this desk again, and "
    "your water bottle is starting to look emotionally available. "
    "refill me. - mug"
)


def main() -> None:
    assert 1 <= len(TEXT) <= 160, len(TEXT)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
