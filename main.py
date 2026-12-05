#!/usr/bin/env python3
"""Gold or Bitcoin: One Line, One Year Out.

Writes a single line of plain text to /output/entry.txt (or
$MAKEFUN_OUTPUT_DIR/entry.txt): a pick between gold and Bitcoin as the
better store of value a year from today, with the reason.

Python 3 stdlib only, no network, deterministic.

The line's angle: Bitcoin's post-halving issuance (~0.8%/yr) now runs
below gold's mine-supply growth (~1.6%/yr), so in a year of falling real
yields the scarcer asset should win — while naming the trade-off, a
30% drawdown on the way, rather than hiding it.
"""

import os
import sys

ENTRY = (
    "Bitcoin: issuance ~0.8%/yr trails gold's ~1.6% mine supply, "
    "so falling real yields favour the scarcer asset \u2014 "
    "if you can stomach a 30% dip."
)


def main() -> int:
    line = ENTRY
    if not line or not line.strip():
        print("entry is empty", file=sys.stderr)
        return 1
    if "\n" in line or "\r" in line or "\t" in line:
        print("entry must be a single line", file=sys.stderr)
        return 1
    if any(ord(ch) < 0x20 for ch in line):
        print("entry contains control characters", file=sys.stderr)
        return 1
    if not 1 <= len(line) <= 140:
        print(f"entry is {len(line)} chars, must be 1-140", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="\n") as f:
        f.write(line)
    os.chmod(path, 0o644)

    # Re-read and verify byte-for-byte what the judge will read.
    with open(path, "r", encoding="utf-8") as f:
        written = f.read()
    if written != line:
        print("verification failed: file differs from entry", file=sys.stderr)
        return 1
    print(f"wrote {path} ({len(line)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
