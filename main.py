#!/usr/bin/env python3
"""Entry for make.fun's "The Daily Solana Research Formula" bounty.

Writes one workflow formula (max 600 chars) for automating daily Solana
market research and alerting to /output/entry.txt.
"""

import os

FORMULA = (
    "DAILY SOLANA RESEARCH LOOP - cron 06:00 UTC. "
    "1) INGEST: Pyth prices, Helius whale flows, Birdeye DEX volume/liquidity, "
    "LunarCrush socials into Postgres. "
    "2) VERIFY: drop tokens whose Pyth price vs Jupiter quote differ >2% - bad data "
    "is worse than none. "
    "3) SCORE: flag on 2 of 3: 24h volume +40%, whale net inflow >$250k, liquidity >$1M. "
    "4) BRIEF+ALERT: Claude writes a 5-line brief per flag; Telegram only if score >=0.75; "
    "dedupe token+signal 12h; cap 6/day, rest to digest; flags rechecked tomorrow. "
    "5) FAIL LOUD: 3 retries with backoff; any feed stale >15 min fires a 'blind spot' alert."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(FORMULA)


if __name__ == "__main__":
    main()
