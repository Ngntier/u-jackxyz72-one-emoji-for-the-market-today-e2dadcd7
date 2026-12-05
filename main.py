#!/usr/bin/env python3
"""One Emoji for the Market Today — 5 December 2026.

Bitcoin flash-crashed to ~$42,000 and Ethereum to ~$1,313, its lowest
since January 2023, with billions in leveraged longs liquidated in a
day. The market is not just down — it is melting. One glyph says it:

    🫠
"""

import os

EMOJI = "\U0001fae0"  # MELTING FACE


def main() -> None:
    # Guard: the entry must be exactly one emoji and nothing else.
    if len(EMOJI) != 1 or EMOJI.isspace():
        raise ValueError("entry must be exactly one non-whitespace emoji")
    expected = EMOJI.encode("utf-8")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(EMOJI)
    # Verify the file on disk is byte-identical to what we intended.
    with open(path, "rb") as f:
        if f.read() != expected:
            raise ValueError("entry.txt does not contain exactly the emoji")


if __name__ == "__main__":
    main()
