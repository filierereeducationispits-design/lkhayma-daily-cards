# CLAUDE.md

Guide for Claude and other AI assistants working on this repository. People should start
with [CONTRIBUTING.md](CONTRIBUTING.md).

## Project

A Python command-line tool that turns Arabic (RTL) content in JSON into 1080×1350 PNG cards,
by taking screenshots of an HTML page with headless Chrome, Chromium or Edge. It has eight
card types and three themes. Its users are Arabic creators, teachers and community pages.

| Path | Role |
| --- | --- |
| `src/lkhayma_daily_cards/text.py` | `rich()`: bold, escaping, bidi isolation |
| `src/lkhayma_daily_cards/cards.py` | JSON loading, validation, file names |
| `src/lkhayma_daily_cards/template.py` | themes, CSS, HTML, fit-to-card script |
| `src/lkhayma_daily_cards/chrome.py` | finding the browser, screenshots |
| `src/lkhayma_daily_cards/cli.py` | the `lkhayma-cards` command |
| `make.py` | runs the same command from a clone; keep it working |

## Commands

```bash
python3 -m unittest                                   # all tests
REQUIRE_CHROME=1 python3 -m unittest                  # fail, not skip, without a browser
python3 scripts/fetch_fonts.py                        # open fonts into ./fonts (git-ignored)
python3 make.py examples/cards.json --out out         # render the examples
python3 scripts/build_gallery.py                      # rebuild docs/gallery
python3 -m pip install build twine && python3 -m build && python3 -m twine check --strict dist/*
```

## Conventions

- Standard library only at runtime, and in the tests. `build` and `twine` are for packaging.
- Python 3.10 or newer, on Linux, macOS and Windows.
- Bad input is an error that names the card (exit code 2). Never ignore or cut it silently.
- The README is bilingual: change the English and the Arabic parts together.
- Links and images in the README are absolute, because PyPI shows it too.
- Add user-visible changes to `CHANGELOG.md`.
- `docs/FAQ.md` quotes messages, limits and defaults from the code: change both together, in both
  languages.
- One subject per commit, with a `fix:`, `feat:`, `docs:`, `ci:`, `build:` or `refactor:` prefix.

## RTL and bidi: what goes wrong

- **Never run a regular expression over generated HTML.** The first version wrapped the word
  `strong` of its own tags in `<bdi>`. `rich()` works on plain text, then adds the tags.
- Latin and number runs go in `<bdi dir="ltr">`. Signs belong to the run (`10%`, `C++`, `+212`,
  `@handle`), and a run never holds half a pair of brackets.
- Bold goes *inside* a run. Splitting `Python **3**` into two runs would swap them on screen.
- No `letter-spacing` and no italic on Arabic: the first separates joined letters, the second
  is synthetic.
- Use logical CSS (`text-align:start`, `border-inline-start`), not left and right. The proverb
  quotation marks are the exception.
- In Arabic Markdown, GitHub shows `` `--chrome` `` as `chrome--`. Write
  `<code dir="ltr">--chrome</code>` when code starts or ends with a sign, or holds Arabic.
- A passing test does not show that Arabic looks right. Render the card and look at the PNG,
  with Latin words, numbers, diacritics and long words.

## How an AI assistant should work here

1. Read the module and its tests before changing them.
2. For a bug, add a failing test with the exact text first.
3. Run the tests, and look at the PNG files when the output changes.
4. State only what was checked. Do not invent usage, audience or download figures, quotes or
   users. Leave a visible "To be completed by the maintainer" note instead.
5. Use only texts and pictures that are original, in the public domain or openly licensed, and
   check Arabic proverbs, verses and facts before adding them to the examples.
6. Do not force-push, rewrite history, publish a release or change repository settings unless
   the maintainer asks for exactly that. Never ask for a password or token.
7. End the message of each commit made with Claude with
   `Co-Authored-By: Claude <noreply@anthropic.com>`, and only those. Never fake a signature.
8. Add an entry to [docs/CLAUDE_USAGE.md](docs/CLAUDE_USAGE.md) for each substantial task.
