#!/usr/bin/env python3
"""SOL Tomorrow: The Sharpest Call Wins — make.fun entry.

Writes one sharp, deterministic SOL price call for tomorrow to
/output/entry.txt. Python stdlib only, no network access at run time:
the call below is hard-coded from the live level checked at build time.

Live anchor (2026-12-04 ~17:01 WIB / 10:01 UTC, Binance SOL/USDT):
  spot $66.58, day open $65.33, high $70.90, low $62.35,
  previous close $65.32 (+1.93% on the day).
  Prior closes: 2026-12-03 $68.76, 2026-12-02 $70.55, 2026-12-01 $72.49.
  Liquidation map: largest short cluster $70.13, largest long cluster $64.60.
Thesis: SOL washed out to $62.35 intraday and bounced to $66.58, so dip
buyers defended the low; the $70.13 short cluster above is the magnet for
tomorrow's rebound, with $64.60 as the checkable invalidation level.
"""

import os

CALL = (
    "SOL closes tomorrow at $69.80, rebounding from today's $62.35 washout "
    "as dip buyers defend support, reclaim $67.50, and short liquidations "
    "cluster at $70.13. "
    "Invalidated if SOL closes below $64.60, the largest long-liquidation level."
)

OUTPUT_PATH = "/output/entry.txt"


def main() -> None:
    text = CALL.strip()
    if not 1 <= len(text) <= 300:
        raise ValueError(f"entry must be 1-300 chars, got {len(text)}")
    sentences = [s for s in text.split(". ") if s.strip()]
    if not 1 <= len(sentences) <= 2:
        raise ValueError(f"entry must be 1-2 sentences, got {len(sentences)}")
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="") as f:
        f.write(text)
    print(text)


if __name__ == "__main__":
    main()
