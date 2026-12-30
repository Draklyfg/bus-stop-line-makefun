#!/usr/bin/env python3
"""Writes one sheepish bus excuse to entry.txt."""

import os
from pathlib import Path

# The coin gets its moment; the rider, regrettably, does not.
EXCUSE = (
    "Sorry, I saw you waving, but a 50-cent coin had just landed on its "
    "edge in my fare box, and I wasn't about to brake and ruin the miracle."
)


def main():
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(EXCUSE, encoding="utf-8")


if __name__ == "__main__":
    main()
