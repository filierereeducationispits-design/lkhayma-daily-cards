# Contributing · المساهمة

Bug reports, fixes, themes and translations are welcome, in English, Arabic or French.
المساهمات مرحّب بها بالعربية أو الإنجليزية أو الفرنسية.

Have a question first? Read the [FAQ](docs/FAQ.md), then ask in [Discussions](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/discussions).
Use [Issues](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/issues/new/choose) for bugs. لديك سؤال؟ راجع [الأسئلة الشائعة](docs/FAQ.md#بالعربية) ثم اسأل في النقاشات.

## Set up

```bash
git clone https://github.com/filierereeducationispits-design/lkhayma-daily-cards
cd lkhayma-daily-cards
python3 scripts/fetch_fonts.py            # Lalezar and El Messiri, into ./fonts
python3 make.py examples/cards.json --out out
python3 -m unittest                       # nothing to install
```

The tests that render PNG files are skipped when no Chrome, Chromium or Edge is found.

## Where things are

| File in `src/lkhayma_daily_cards/` | Role |
| --- | --- |
| `text.py` | bold, escaping, bidi isolation |
| `cards.py` | JSON loading and validation |
| `template.py` | themes, CSS and HTML |
| `chrome.py` | finding the browser, screenshots |
| `cli.py` | command line |

## Rules

- No runtime dependency: standard library only.
- Add a test for each bug fix. For a bidi bug, put the exact text in `tests/test_text.py`.
- If a card looks different, run `python3 scripts/build_gallery.py` and commit the images.
- Only use text and pictures you have the right to share.
- Add a line to `CHANGELOG.md`, and update `docs/FAQ.md` if an answer there changes.
- Work done with an AI assistant is welcome if you say so: see [CLAUDE.md](CLAUDE.md) and the
  [usage log](docs/CLAUDE_USAGE.md).

## Releasing (maintainer)

One-time setup:

1. On <https://pypi.org/manage/account/publishing/>, add a *pending publisher* for GitHub:
   project `lkhayma-daily-cards`, owner `filierereeducationispits-design`,
   repository `lkhayma-daily-cards`, workflow `publish.yml`, environment `pypi`.
2. Optional: in the repository settings, protect the `pypi` environment with a required reviewer.

For each version:

1. Set `__version__` in `src/lkhayma_daily_cards/__init__.py` and the date in `CHANGELOG.md`.
2. Wait for CI to pass on `main`.
3. Publish a GitHub release with the tag `v<version>`. The `Publish to PyPI` workflow does the rest.
