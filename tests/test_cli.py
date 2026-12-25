"""Command line, up to real PNG files when a browser is available."""
import contextlib
import io
import json
import os
import subprocess
import sys
import tempfile
import unittest
from pathlib import Path

from lkhayma_daily_cards.chrome import ChromeError, find_chrome, png_size
from lkhayma_daily_cards.cli import main

from . import ROOT

try:
    CHROME = find_chrome()
except ChromeError:
    if os.environ.get("REQUIRE_CHROME"):  # set in CI, where skipping would hide a failure
        raise
    CHROME = None


class CliTest(unittest.TestCase):
    def setUp(self):
        folder = tempfile.TemporaryDirectory()
        self.addCleanup(folder.cleanup)
        self.tmp = Path(folder.name)

    def run_cli(self, cards, *options):
        source = self.tmp / "cards.json"
        source.write_text(json.dumps(cards), encoding="utf-8")
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            code = main([str(source), "--out", str(self.tmp / "out"), *options])
        return code, out.getvalue(), err.getvalue()

    def test_invalid_input_exits_with_2_and_writes_nothing(self):
        code, _, err = self.run_cli([{"headline": "x", "name": "../evil"}])
        self.assertEqual(code, 2)
        self.assertIn("error: card 1 (../evil): invalid name", err)
        self.assertFalse((self.tmp / "out").exists())

    def test_missing_assets_and_browser(self):
        self.assertEqual(self.run_cli([{"headline": "x"}], "--fonts", "nowhere")[0], 2)
        self.assertEqual(self.run_cli([{"headline": "x"}], "--mark", "nowhere.png")[0], 2)
        self.assertEqual(self.run_cli([{"headline": "x"}], "--chrome", "nowhere")[0], 1)

    @unittest.skipUnless(CHROME, "no Chrome, Chromium or Edge on this machine")
    def test_make_py_renders_the_examples(self):
        out = self.tmp / "بطاقات"
        done = subprocess.run(
            [sys.executable, str(ROOT / "make.py"), str(ROOT / "examples" / "cards.json"),
             "--out", str(out)],
            capture_output=True, cwd=self.tmp, timeout=600,
        )
        self.assertEqual(done.returncode, 0, done.stderr.decode("utf-8", "replace"))
        self.assertNotIn(b"too long", done.stderr)
        self.assertNotIn(b"could not check", done.stderr)
        images = sorted(out.glob("*.png"))
        self.assertEqual(len(images), 8)
        for image in images:
            self.assertEqual(png_size(image), (1080, 1350))

    @unittest.skipUnless(CHROME, "no Chrome, Chromium or Edge on this machine")
    def test_text_that_cannot_fit_is_reported(self):
        long = "كلمة " * 60
        code, _, err = self.run_cli([
            {"name": "fits", "headline": "عنوان", "body": long},
            {"name": "cut", "headline": "عنوان", "body": long * 10},
        ])
        self.assertEqual(code, 0)
        self.assertIn("cut: the text is too long", err)
        self.assertNotIn("fits:", err)
