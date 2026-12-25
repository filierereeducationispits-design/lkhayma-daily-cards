"""Find Chrome/Chromium/Edge and take the screenshots."""
import os
import re
import shutil
import struct
import subprocess
import sys
import tempfile
from pathlib import Path

from .template import H, W

COMMANDS = (
    "google-chrome", "google-chrome-stable", "chromium", "chromium-browser",
    "chrome", "microsoft-edge", "microsoft-edge-stable", "msedge",
)
WINDOWS_PATHS = (
    r"Google\Chrome\Application\chrome.exe",
    r"Chromium\Application\chrome.exe",
    r"Microsoft\Edge\Application\msedge.exe",
)
MAC_APPS = ("Google Chrome", "Chromium", "Microsoft Edge")
LINUX_PATHS = (
    "/usr/bin/google-chrome", "/opt/google/chrome/chrome", "/usr/bin/chromium",
    "/usr/bin/chromium-browser", "/snap/bin/chromium", "/usr/bin/microsoft-edge",
)


class ChromeError(RuntimeError):
    """Chrome is missing or did not produce a card."""


def candidate_paths(platform=sys.platform, env=os.environ):
    """Usual install locations on this platform."""
    if platform == "win32":
        bases = [env.get(k) for k in ("PROGRAMFILES", "PROGRAMFILES(X86)", "LOCALAPPDATA")]
        return [base.rstrip("\\") + "\\" + rel for rel in WINDOWS_PATHS for base in bases if base]
    if platform == "darwin":
        homes = ["/Applications", os.path.expanduser("~/Applications")]
        return ["%s/%s.app/Contents/MacOS/%s" % (h, app, app) for app in MAC_APPS for h in homes]
    return list(LINUX_PATHS)


def find_chrome(explicit=None):
    """Return the browser to use: --chrome, then CHROME_BIN, PATH, usual places.

    A browser that was asked for but does not exist is an error, not a reason
    to pick another one silently.
    """
    for source, value in (("--chrome", explicit), ("CHROME_BIN", os.environ.get("CHROME_BIN"))):
        if value:
            path = shutil.which(os.path.expanduser(value))
            if not path:
                raise ChromeError("%s: no executable found at %s" % (source, value))
            return path
    for path in [shutil.which(name) for name in COMMANDS] + candidate_paths():
        if path and os.path.isfile(path):
            return path
    raise ChromeError(
        "Chrome, Chromium or Edge was not found. Install one, or give its path "
        "with --chrome or the CHROME_BIN environment variable."
    )


def png_size(path):
    """Return (width, height) of a PNG file, or None if it is not one."""
    with open(path, "rb") as fh:
        head = fh.read(24)
    if len(head) < 24 or not head.startswith(b"\x89PNG\r\n\x1a\n"):
        return None
    return struct.unpack(">II", head[16:24])


def screenshot(page, out_path, chrome, no_sandbox=False, timeout=120):
    """Render the HTML text ``page`` to ``out_path``; return a warning or None."""
    if hasattr(os, "geteuid") and os.geteuid() == 0:
        no_sandbox = True  # Chrome refuses to start as root with its sandbox
    with tempfile.TemporaryDirectory(prefix="lkhayma-", ignore_cleanup_errors=True) as tmp:
        source, shot = Path(tmp, "card.html"), Path(tmp, "card.png")
        source.write_text(page, encoding="utf-8")
        command = [
            chrome, "--headless=new", "--disable-gpu", "--hide-scrollbars",
            "--no-first-run", "--no-default-browser-check", "--disable-extensions",
            "--force-device-scale-factor=1", "--window-size=%d,%d" % (W, H),
            "--user-data-dir=%s" % Path(tmp, "profile"),
            "--screenshot=%s" % shot, "--dump-dom",
        ]
        if no_sandbox:
            command.append("--no-sandbox")
        command.append(source.as_uri())
        try:
            done = subprocess.run(command, capture_output=True, timeout=timeout)
        except subprocess.TimeoutExpired as exc:
            raise ChromeError("Chrome did not answer within %d seconds" % timeout) from exc
        except OSError as exc:
            raise ChromeError("cannot start %s: %s" % (chrome, exc)) from exc
        size = png_size(shot) if shot.is_file() else None
        if done.returncode or size != (W, H):
            detail = done.stderr.decode("utf-8", "replace").strip()[-600:]
            raise ChromeError(
                "Chrome failed (exit code %s, image %s)%s"
                % (done.returncode, size or "missing", "\n" + detail if detail else "")
            )
        shutil.move(str(shot), str(out_path))
    fit = re.search(rb'<html[^>]*\bdata-fit="(\w+)"', done.stdout)
    if not fit:
        return "could not check whether the text fits; look at the image"
    if fit.group(1) == b"overflow":
        return "the text is too long for the card and is cut; shorten it"
    return None
