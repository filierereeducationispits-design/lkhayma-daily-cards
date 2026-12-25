#!/usr/bin/env python3
"""Run lkhayma-daily-cards from a clone, without installing it.

Usage:
    python3 make.py examples/cards.json --out out

Optional assets next to this script or in the current folder:
fonts/Lalezar.ttf, fonts/ElMessiri.ttf and mark.png (logo).
"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "src"))

from lkhayma_daily_cards.cli import main  # noqa: E402

if __name__ == "__main__":
    sys.exit(main(asset_dirs=(HERE, ".")))
