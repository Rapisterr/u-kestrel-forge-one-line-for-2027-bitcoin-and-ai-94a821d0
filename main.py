#!/usr/bin/env python3
"""One Line for 2027: Bitcoin and AI.

Writes a single honest, checkable prediction about Bitcoin and AI agents
in 2027 to /output/entry.txt.

Prediction (134 chars, anchored on BTC ~$49,000 on 10 Dec 2026, CoinGecko):
  I bet Bitcoin closes 2027 above $75,000, and at least one AI agent
  will have moved over $1 million of it in a single autonomous trade.

The line is one sentence, honestly hedged ("I bet"), and checkable at the
end of 2027: the 31 Dec 2027 close vs $75,000, plus one documented
$1M+ autonomous agent trade during the year.
"""

import os

LINE = (
    "I bet Bitcoin closes 2027 above $75,000, and at least one AI agent "
    "will have moved over $1 million of it in a single autonomous trade."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
