#!/usr/bin/env python3
"""make.fun entry: One Line for the Friday Night Hotfix.

Writes one line to /output/entry.txt: a single-line commit message
for a hotfix pushed straight to production on a Friday night.
"""

TEXT = "hotfix: reverted the fix that fixed the fix"


def main() -> None:
    import os

    assert 1 <= len(TEXT) <= 280, "entry must be 1-280 characters"
    assert TEXT.strip() and "\n" not in TEXT, "entry must be a single line"
    assert TEXT == TEXT.strip(), "entry must not start or end with whitespace"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT)


if __name__ == "__main__":
    main()
