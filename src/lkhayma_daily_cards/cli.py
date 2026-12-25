"""Command line: lkhayma-cards cards.json --out out"""
import argparse
import os
import sys
from pathlib import Path

from . import __version__
from .cards import THEMES, TYPES, CardError, load
from .chrome import ChromeError, find_chrome, screenshot
from .template import FONT_FILES, card_html

EPILOG = """\
Card fields: type (%s), theme (%s), headline, kicker, body, footer, brand,
image (path relative to the JSON file) and name (output file name).
Exit codes: 0 done, 1 rendering failed, 2 invalid input.""" % ("|".join(TYPES), "|".join(THEMES))


def build_parser():
    parser = argparse.ArgumentParser(
        prog="lkhayma-cards",
        description="Turn Arabic (RTL) content in JSON into 1080x1350 PNG cards.",
        epilog=EPILOG,
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )
    parser.add_argument("input", help="JSON file with the cards")
    parser.add_argument("--out", default="out", help="output folder (default: out)")
    parser.add_argument("--chrome", metavar="PATH",
                        help="Chrome/Chromium/Edge to use (default: $CHROME_BIN, then auto-detect)")
    parser.add_argument("--fonts", metavar="DIR",
                        help="folder with Lalezar.ttf and ElMessiri.ttf (default: ./fonts)")
    parser.add_argument("--mark", metavar="FILE", help="logo image (default: ./mark.png if present)")
    parser.add_argument("--no-sandbox", action="store_true",
                        help="disable Chrome's sandbox (needed in some containers)")
    parser.add_argument("--version", action="version", version="%(prog)s " + __version__)
    return parser


def _warn(message):
    print("warning: " + message, file=sys.stderr)


def _find_assets(args, asset_dirs):
    fonts, mark = args.fonts, args.mark
    if fonts and not os.path.isdir(fonts):
        raise CardError("--fonts: no such folder: %s" % fonts)
    if mark and not os.path.isfile(mark):
        raise CardError("--mark: no such file: %s" % mark)
    for base in asset_dirs:
        fonts = fonts or (Path(base, "fonts") if Path(base, "fonts").is_dir() else None)
        mark = mark or (Path(base, "mark.png") if Path(base, "mark.png").is_file() else None)
    missing = [name for _, name in FONT_FILES if not fonts or not Path(fonts, name).is_file()]
    if missing:
        _warn("%s not found, using system fonts (see --fonts)" % " and ".join(missing))
    return fonts, mark


def main(argv=None, asset_dirs=(".",)):
    for stream in (sys.stdout, sys.stderr):  # Arabic names on a legacy Windows console
        if hasattr(stream, "reconfigure"):
            stream.reconfigure(errors="backslashreplace")
    args = build_parser().parse_args(argv)
    try:
        cards, warnings = load(args.input)
        fonts, mark = _find_assets(args, asset_dirs)
    except CardError as exc:
        for problem in exc.problems:
            print("error: " + problem, file=sys.stderr)
        return 2
    for message in warnings:
        _warn(message)
    try:
        chrome = find_chrome(args.chrome)
        os.makedirs(args.out, exist_ok=True)
        for card in cards:
            out_path = os.path.join(args.out, card["name"] + ".png")
            problem = screenshot(card_html(card, fonts, mark), out_path, chrome, args.no_sandbox)
            if problem:
                _warn("%s: %s" % (card["name"], problem))
            print(out_path, flush=True)
    except (ChromeError, OSError) as exc:
        print("error: %s" % exc, file=sys.stderr)
        return 1
    return 0
