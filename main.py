"""Entry for make.fun bounty u-shino-bitcoin-closing-price-on-7-december-ce99d0a2.

Writes exactly one short text to $MAKEFUN_OUTPUT_DIR/entry.txt holding
exactly two things: one exact Bitcoin price in USD for the Binance
BTC/USDT daily close on 7 December 2026, and one sentence of concrete
reasoning naming the level, catalyst and flow behind that number.
Standard library only; no network, no randomness, no file reads.
"""

import os
import sys

PRICE_USD = 44500

REASON = (
    "The bounce off the $40,833 post-quantum flush low stalls just under "
    "the $45,028 5 December close as the $3.8-5B liquidation washout "
    "exhausts sellers while $45,000-$45,500 supply caps the recovery."
)

ENTRY_TEXT = (
    f"Bitcoin (BTC/USDT) closes 7 December 2026 at ${PRICE_USD:,}. {REASON}"
)


def main() -> int:
    # Format guard: exactly one price call and exactly one reasoning
    # sentence (two sentences total: the call, then the reason).
    sentences = [s for s in ENTRY_TEXT.split(". ") if s.strip()]
    if len(sentences) != 2:
        print("entry must hold exactly two sentences", file=sys.stderr)
        return 1
    if ENTRY_TEXT.count(f"${PRICE_USD:,}") != 1:
        print("entry must hold exactly one price call", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR")
    if not out_dir:
        print("MAKEFUN_OUTPUT_DIR is not set", file=sys.stderr)
        return 1
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY_TEXT + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
