#!/usr/bin/env python3
"""One Bold Line: Crypto and AI Predictions for 2027.

Writes a single bold, specific, checkable prediction for crypto and AI
in 2027 to /output/entry.txt (UTF-8, 1-200 characters).
"""

import os

PREDICTION = (
    "By December 2027, AI agents will execute over half of all on-chain "
    "trades, and the largest wallet on Solana will belong to an agent "
    "whose keys no human ever held."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(PREDICTION)


if __name__ == "__main__":
    main()
