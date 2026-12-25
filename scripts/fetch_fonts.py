#!/usr/bin/env python3
"""Download the two open fonts used by the templates into ./fonts.

Lalezar and El Messiri are published by Google Fonts under the SIL Open Font
License 1.1. They are not part of this repository; the licence texts are saved
next to them.
"""
import hashlib
import sys
import urllib.request
from pathlib import Path

BASE = "https://raw.githubusercontent.com/google/fonts/main/ofl/"
FILES = {
    "Lalezar.ttf": (
        "lalezar/Lalezar-Regular.ttf",
        "7b80807bc831f141de0f7dcf6816412bf0c548968d548c5156ca388733390ea9",
    ),
    "ElMessiri.ttf": (
        "elmessiri/ElMessiri%5Bwght%5D.ttf",
        "5d58d5259d2accccba39cffe12e1226e88b6afc5150e3605eb2a9c2fe06ccab0",
    ),
    "Lalezar-OFL.txt": ("lalezar/OFL.txt", None),
    "ElMessiri-OFL.txt": ("elmessiri/OFL.txt", None),
}


def main():
    folder = Path(sys.argv[1] if len(sys.argv) > 1 else "fonts")
    folder.mkdir(parents=True, exist_ok=True)
    for name, (path, digest) in FILES.items():
        with urllib.request.urlopen(BASE + path, timeout=60) as response:
            data = response.read()
        if digest and hashlib.sha256(data).hexdigest() != digest:
            sys.exit("%s: unexpected content, the font was updated upstream; not saved" % name)
        (folder / name).write_bytes(data)
        print(folder / name)


if __name__ == "__main__":
    main()
