#!/usr/bin/env python3
"""Render every card type in every theme into docs/gallery (needs ./fonts)."""
import json
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "src"))

from lkhayma_daily_cards.cards import THEMES  # noqa: E402
from lkhayma_daily_cards.cli import main  # noqa: E402

if __name__ == "__main__":
    examples = ROOT / "examples"
    cards = json.loads((examples / "cards.json").read_text(encoding="utf-8"))["cards"]
    gallery = []
    for card in cards:
        if "image" in card:
            card["image"] = str(examples / card["image"])
        for theme in THEMES:
            gallery.append({**card, "theme": theme, "name": "%s-%s" % (card["type"], theme)})
    with tempfile.TemporaryDirectory() as tmp:
        source = Path(tmp, "gallery.json")
        source.write_text(json.dumps(gallery), encoding="utf-8")
        sys.exit(main([str(source), "--out", str(ROOT / "docs" / "gallery"),
                       "--fonts", str(ROOT / "fonts")]))
