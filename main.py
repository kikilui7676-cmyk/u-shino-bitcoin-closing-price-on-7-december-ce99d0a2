#!/usr/bin/env python3
"""Write the 7 December 2026 Bitcoin closing-price call to entry.txt.

The call: $45,724, the 38.2% Fibonacci retracement of the 4 December
high ($53,637) down to the 5 December flush low ($40,833). Reference:
BTC/USDT live $46,155 on Binance at 22:01 UTC 6 December 2026, after a
14.7% rebound off the low into the $47,000-$48,500 resistance wall.
The entry holds exactly two things, per the bounty description: one
exact price and one sentence of concrete reasoning.
"""

import os
import sys

PRICE = "$45,724"
REASON = (
    "Bitcoin's rebound from the $40,833 flush low stalls under the "
    "$47,500 resistance wall and settles at the 38.2% Fibonacci "
    "retracement of the Dec 4 high ($53,637) to the Dec 5 low."
)

ENTRY = PRICE + ": " + REASON


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    if len(ENTRY) > 200:
        print("entry is %d chars, over the 200-char title cap" % len(ENTRY),
              file=sys.stderr)
        return 1
    assert not ENTRY.endswith("\n"), "no trailing newline"
    assert ENTRY.count("$") == 4, "price + three level references, nothing else"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)
    print("wrote %d chars" % len(ENTRY))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
