#!/usr/bin/env python3
"""The Daily Solana Research Formula — one-liner entry for make.fun.

The entry program writes the entry text to the grader's output file.
Gate: 600 characters of UTF-8 text, written 2026-12-08.
"""

import os

MAX_CHARS = 600

PARTS = (
    "DAILY SOL LOOP: 1) Pull Birdeye prices, Helius on-chain flows, SolanaFloor floors and LunarCrush sentiment at 06:00 UTC. 2) Flag only moves over 8% with volume 2x its 7-day median and whale wallets net buying. "
    "3) Score momentum x volume surprise x sentiment; ignore anything under 6/10. 4) Send one Telegram digest at 07:00 UTC, dedupe token+signal for 24h. 5) Log each alert's 24h outcome; retire signals wrong 3 days running."
)


def entry_text() -> str:
    """Join the parts and check the gate."""
    text = "".join(PARTS)
    if not 1 <= len(text) <= MAX_CHARS:
        raise ValueError("entry text outside the gate")
    if not text.strip():
        raise ValueError("entry text is blank")
    return text


# Entry point: write entry.txt and exit.
def main() -> None:
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as handle:
        handle.write(entry_text() + "\n")


if __name__ == "__main__":
    main()
