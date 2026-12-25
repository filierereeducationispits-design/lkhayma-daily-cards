import os
import sys
import tempfile
import unittest
from pathlib import Path
from unittest import mock

from lkhayma_daily_cards import chrome


class FindChromeTest(unittest.TestCase):
    def test_option_wins_over_environment(self):
        with mock.patch.dict(os.environ, {"CHROME_BIN": "missing-browser"}):
            self.assertEqual(chrome.find_chrome(sys.executable), sys.executable)

    def test_environment_variable(self):
        with mock.patch.dict(os.environ, {"CHROME_BIN": sys.executable}):
            self.assertEqual(chrome.find_chrome(), sys.executable)

    def test_wrong_path_is_an_error(self):
        with self.assertRaisesRegex(chrome.ChromeError, "--chrome"):
            chrome.find_chrome("missing-browser")
        with mock.patch.dict(os.environ, {"CHROME_BIN": "missing-browser"}):
            with self.assertRaisesRegex(chrome.ChromeError, "CHROME_BIN"):
                chrome.find_chrome()

    def test_not_found(self):
        with mock.patch.dict(os.environ, {"CHROME_BIN": ""}), \
                mock.patch.object(chrome.shutil, "which", return_value=None), \
                mock.patch.object(chrome, "candidate_paths", return_value=[]):
            with self.assertRaisesRegex(chrome.ChromeError, "not found"):
                chrome.find_chrome()

    def test_known_places(self):
        env = {"PROGRAMFILES": r"C:\Program Files", "LOCALAPPDATA": r"C:\Users\x\AppData\Local"}
        windows = chrome.candidate_paths("win32", env)
        self.assertIn(r"C:\Program Files\Google\Chrome\Application\chrome.exe", windows)
        self.assertIn(r"C:\Users\x\AppData\Local\Chromium\Application\chrome.exe", windows)
        self.assertIn(r"C:\Program Files\Microsoft\Edge\Application\msedge.exe", windows)
        self.assertIn("/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                      chrome.candidate_paths("darwin", {}))
        self.assertIn("/usr/bin/chromium", chrome.candidate_paths("linux", {}))


class ScreenshotTest(unittest.TestCase):
    def test_a_program_that_writes_no_image_is_an_error(self):
        with tempfile.TemporaryDirectory() as tmp:
            out = Path(tmp, "x.png")
            with self.assertRaisesRegex(chrome.ChromeError, "Chrome failed"):
                chrome.screenshot("<p>", out, sys.executable)
            self.assertFalse(out.exists())
