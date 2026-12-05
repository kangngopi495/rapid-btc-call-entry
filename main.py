"""Rapid BTC Call Sprint — one-line Bitcoin price call.

Writes one committed sentence to /output/entry.txt: direction
(falls), level ($42,000), timeframe (48 hours), and the mechanism
behind it — a leveraged-long liquidation cascade after the -16%
flush, with $46,000 flipped from support to resistance.

Standard library only, deterministic, no network, no secrets.
The output is validated before writing: exactly one line,
1-160 characters, so it passes the competition gate.
"""

import os
from pathlib import Path

ENTRY = (
    "Bitcoin falls to $42,000 within 48 hours as the -16% flush "
    "triggers a leveraged-long liquidation cascade, with $46,000 "
    "now resistance, not support."
)


def main() -> None:
    if not 1 <= len(ENTRY) <= 160:
        raise ValueError(f"entry must be 1-160 characters, got {len(ENTRY)}")
    if "\n" in ENTRY or "\r" in ENTRY:
        raise ValueError("entry must be a single line")
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
