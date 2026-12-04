#!/usr/bin/env python3
"""The Headline From Crypto's Last Day.

Writes one newspaper headline to /output/entry.txt, the file the
make.fun gate reads.

The headline is written as a newspaper obituary notice rather than a
market report: an age ("17"), a quiet death, and a survivors line
with a concrete count. The joke lands in the last clause -- the
14,000 surviving altcoins all skipping the funeral -- instead of
in a price going to zero, which every other entry will say.
"""

import os
import sys

MAX_HEADLINE_CHARS = 200  # the gate accepts 1 to 200 characters

HEADLINE = (
    "Cryptocurrency, 17, Dies Quietly in Its Sleep; "
    "Survived by 14,000 Altcoins, None of Which Attend the Funeral"
)


def validate(text: str) -> str:
    """Return the headline stripped, or raise if it fails the gate."""
    cleaned = text.strip()
    if not cleaned:
        raise ValueError("headline is empty")
    if len(cleaned) > MAX_HEADLINE_CHARS:
        raise ValueError(
            f"headline is {len(cleaned)} chars, over the "
            f"{MAX_HEADLINE_CHARS} limit"
        )
    return cleaned


def main() -> int:
    output_path = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    try:
        text = validate(HEADLINE)
    except ValueError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as handle:
        handle.write(text)
    print(text)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
