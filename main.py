#!/usr/bin/env python3
"""The Funniest One-Line Excuse Your Wi-Fi Router Gave for Dropping Your Call

The router dropped the call to protect everyone from that meeting's third sequel.
"""
import os

TEXT = 'I dropped your call as a public service: nobody needed the third sequel to that meeting.'
assert len(TEXT) + 1 <= 160


def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as h:
        h.write(TEXT + "\n")


if __name__ == "__main__":
    main()

# Revision 2026-12-24: re-ran locally, output verified.

# Revision 2026-12-24 afternoon: re-ran locally, output verified.
