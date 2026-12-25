#!/usr/bin/env python3
"""lkhayma-daily-cards — Arabic (RTL) social-media cards from JSON.

Usage:
    python3 make.py cards.json --out out

Each item in the JSON file (a list, or {"cards": [...]}) becomes one
1080x1350 PNG rendered with headless Chrome/Chromium. Standard library
only. Optional assets next to this script: fonts/Lalezar.ttf,
fonts/ElMessiri.ttf and mark.png (logo). Without them, system fonts are
used and no logo is shown.

Card fields: type (hook|proverb|fact|verse|quiz|word|cta|image),
theme (night|dawn|sand), kicker, headline, body, footer, brand, image.
"""
import argparse
import html
import json
import os
import re
import shutil
import subprocess
import sys
import tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
W, H = 1080, 1350

THEMES = {
    "night": {"bg": "#141210", "ink": "#f4e9d8", "accent": "#d4a24e", "muted": "#b8a88f"},
    "dawn": {"bg": "#f6ead9", "ink": "#2b2118", "accent": "#b4662a", "muted": "#7a6752"},
    "sand": {"bg": "#e8dcc3", "ink": "#33291c", "accent": "#8c5a2b", "muted": "#6f5f49"},
}

# Wrap Latin/digit runs in <bdi> so mixed Arabic/Latin text keeps its order.
LATIN_RUN = re.compile(r"([A-Za-z0-9][A-Za-z0-9 .,_%+@#:/()\-]*[A-Za-z0-9]|[A-Za-z0-9])")


def rich(text):
    """Escape text, honour **bold**, and isolate Latin runs for bidi."""
    if not text:
        return ""
    out = html.escape(str(text))
    out = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", out)
    out = LATIN_RUN.sub(r"<bdi>\1</bdi>", out)
    return out.replace("\n", "<br>")


def headline_size(text):
    n = len(str(text or ""))
    if n <= 18:
        return 118
    if n <= 34:
        return 96
    if n <= 55:
        return 78
    return 64


def font_face():
    faces = []
    for family, fname in (("Lalezar", "Lalezar.ttf"), ("El Messiri", "ElMessiri.ttf")):
        path = os.path.join(HERE, "fonts", fname)
        if os.path.exists(path):
            faces.append(
                "@font-face{font-family:'%s';src:url('file://%s')}" % (family, path)
            )
    return "\n".join(faces)


def card_html(card):
    theme = THEMES.get(card.get("theme", "night"), THEMES["night"])
    ctype = card.get("type", "fact")
    brand = card.get("brand", "الخيمة · LKHAYMA")
    mark = os.path.join(HERE, "mark.png")
    mark_html = (
        '<img class="mark" src="file://%s">' % mark if os.path.exists(mark) else ""
    )
    image_html = ""
    if ctype == "image" and card.get("image"):
        image_html = '<img class="full" src="file://%s">' % os.path.abspath(card["image"])
    body = rich(card.get("body", ""))
    footer = rich(card.get("footer", ""))
    return """<!doctype html><html lang="ar" dir="rtl"><head><meta charset="utf-8">
<style>
%s
*{margin:0;padding:0;box-sizing:border-box}
body{width:%dpx;height:%dpx;background:%s;color:%s;overflow:hidden;
 font-family:'El Messiri',serif;position:relative}
.frame{position:absolute;inset:44px;border:3px solid %s;border-radius:28px;
 padding:72px 64px;display:flex;flex-direction:column;align-items:center;
 text-align:center;justify-content:space-between}
.kicker{font-size:40px;letter-spacing:2px;color:%s}
h1{font-family:'Lalezar','El Messiri',serif;font-size:%dpx;line-height:1.35;
 font-weight:400}
h1 strong{color:%s}
.body{font-size:46px;line-height:1.9;color:%s}
.body strong{color:%s}
.footer{font-size:38px;color:%s}
.brand{display:flex;align-items:center;gap:18px;font-size:36px;color:%s}
.mark{width:72px;height:72px;object-fit:contain}
.full{position:absolute;inset:0;width:100%%;height:100%%;object-fit:cover}
.verse h1{font-style:italic}
</style></head><body class="%s">%s
<div class="frame">
 <div class="kicker">%s</div>
 <div><h1>%s</h1>%s</div>
 <div class="footer">%s</div>
 <div class="brand">%s<span>%s</span></div>
</div></body></html>""" % (
        font_face(), W, H, theme["bg"], theme["ink"], theme["accent"],
        theme["accent"], headline_size(card.get("headline", "")), theme["accent"],
        theme["ink"], theme["accent"], theme["muted"], theme["muted"],
        ctype, image_html, rich(card.get("kicker", "")),
        rich(card.get("headline", "")),
        ('<div class="body">%s</div>' % body) if body else "",
        footer, mark_html, rich(brand),
    )


def find_chrome():
    for name in ("google-chrome", "google-chrome-stable", "chromium",
                 "chromium-browser", "chrome"):
        path = shutil.which(name)
        if path:
            return path
    for path in ("/usr/bin/google-chrome", "/usr/bin/chromium",
                 "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"):
        if os.path.exists(path):
            return path
    return None


def render(card, out_path, chrome):
    with tempfile.NamedTemporaryFile("w", suffix=".html", delete=False,
                                     encoding="utf-8") as fh:
        fh.write(card_html(card))
        page = fh.name
    try:
        subprocess.run(
            [chrome, "--headless=new", "--disable-gpu", "--no-sandbox",
             "--hide-scrollbars", "--window-size=%d,%d" % (W, H),
             "--screenshot=%s" % out_path, "file://%s" % page],
            check=True, capture_output=True, text=True, timeout=120,
        )
    finally:
        os.unlink(page)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("input", help="JSON file with the cards")
    parser.add_argument("--out", default="out", help="output folder")
    args = parser.parse_args(argv)
    chrome = find_chrome()
    if not chrome:
        sys.exit("Chrome/Chromium not found in PATH")
    with open(args.input, encoding="utf-8") as fh:
        data = json.load(fh)
    cards = data["cards"] if isinstance(data, dict) else data
    os.makedirs(args.out, exist_ok=True)
    for i, card in enumerate(cards, 1):
        name = card.get("name") or "card-%02d" % i
        out_path = os.path.join(args.out, name + ".png")
        render(card, out_path, chrome)
        print(out_path)
    return 0


if __name__ == "__main__":
    sys.exit(main())
