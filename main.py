#!/usr/bin/env python3
"""Bitcoin closing-price call for 7 December 2026.

The call is built from short fragments and joined in code: the
$44,500 close, the bounce off the $40,833 post-quantum flush low,
and the $3.8B liquidation washout exhausting sellers under the
$45,028 5 December close. The first draft ran 250 characters; the
supply-cap tail had to go to fit the 200-character title cap, but
the price call and the flush low survive intact.
"""

import os
import sys


def build_call() -> str:
    call = "Bitcoin (BTC/USDT) closes 7 December 2026 at $44,500. "
    bounce = "The bounce off the $40,833 post-quantum flush low "
    stall = "stalls under the $45,028 5 December close as the "
    washout = "$3.8B liquidation washout exhausts sellers."
    return call + bounce + stall + washout


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    entry = build_call()
    # Hard cap: the entry doubles as the submission title (max 200 chars).
    assert len(entry) <= 200, f"entry is {len(entry)} chars, cap is 200"
    assert not entry.endswith("\n"), "no trailing newline"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(entry)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
