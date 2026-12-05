#!/usr/bin/env python3
"""Rapid BTC Call Sprint entry.

One line calling where Bitcoin goes next after the drop below $46,000.
Live price at build time (Sat 5 Dec 2026, 07:56 WIB): $44,619, down
15.7% in 24h and 25.5% in 7 days, with a 24h low of $42,615. The call
below points at the next level down, driven by forced selling.
"""

from pathlib import Path

ENTRY = "Bitcoin tests $42,000 next as forced selling flushes leveraged longs with no bid below the $44,600 breakdown."

OUTPUT_PATH = Path("/output/entry.txt")


def main() -> int:
    if not 1 <= len(ENTRY) <= 160 or "\n" in ENTRY or ENTRY != ENTRY.strip():
        print("ERROR: entry line must be one non-blank line of 1-160 characters")
        return 1
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    written = ENTRY + "\n"
    OUTPUT_PATH.write_text(written, encoding="utf-8")
    # Read the file back and make sure what landed on disk is exactly
    # the line we meant to put there; refuse to claim success otherwise.
    on_disk = OUTPUT_PATH.read_text(encoding="utf-8")
    if on_disk != written:
        print(
            "ERROR: /output/entry.txt does not match the entry line "
            f"(wrote {len(written)} chars, read back {len(on_disk)})"
        )
        return 1
    print(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
