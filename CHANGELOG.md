# Changelog

Format: [Keep a Changelog](https://keepachangelog.com/en/1.1.0/).
Versions follow [Semantic Versioning](https://semver.org/).

## [0.2.0] - Unreleased

### Fixed

- `**bold**` text no longer breaks the HTML: the word "strong" inside the tags
  was itself wrapped in `<bdi>`.
- Signs and brackets stay with their Latin or number run: `10%`, `C++`,
  `@handle`, `+212`, `Python (3.12)`. Dates and prices no longer break across lines.
- The kicker has no letter-spacing any more, which pulled joined Arabic letters apart.
- Verses no longer use a synthetic italic.
- Image and font paths with spaces, quotes or Arabic letters are proper `file://` URIs.
- `image` paths are relative to the JSON file, not to the current folder.
- A stale or missing screenshot is now an error instead of a silent success.

### Added

- A distinct layout for each of the eight card types; quiz answers become boxes.
- Text shrinks to fit, with a warning when it still does not fit.
- Input validation that reports every problem at once, with the card number.
- Chrome, Chromium and Edge are found on Windows, macOS and Linux; `--chrome` and `CHROME_BIN`.
- `--fonts`, `--mark`, `--no-sandbox` and `--version`.
- Installable package with the `lkhayma-cards` command; `make.py` still works from a clone.
- Unit tests, CI on Linux, macOS and Windows, and a gallery of real output.
- A bilingual FAQ (`docs/FAQ.md`), and GitHub Discussions for questions.
- `CLAUDE.md` and a log of how Claude is used in the project.

### Changed

- **Unknown `type` or `theme`, a missing `headline` and a missing image file are errors**
  (exit code 2). They used to be ignored.
- `name` must be a plain file name, so a card can never be written outside the output
  folder. Duplicate names are numbered instead of overwriting each other.
- Chrome's sandbox stays on, except when running as root or with `--no-sandbox`.
- Accent colours of `dawn` and `sand` are slightly darker, for contrast.
- Python 3.10 or newer is required.

## [0.1.0] - 2026-12-25

- First public version: a single `make.py` script.
