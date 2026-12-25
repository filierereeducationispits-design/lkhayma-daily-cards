# How Claude is used in this project

A factual log, newest first. Each entry says what was asked, what was produced, what was
checked and what was not.

## 2026-12-25: FAQ and GitHub Discussions

- **Model:** Claude Opus 5.6, in the Claude app. Same session as the entry below.
- **Asked by the maintainer:** a bilingual FAQ checked against the code, GitHub Discussions with
  a few honest opening posts, and this entry.

### Produced

- [`FAQ.md`](FAQ.md) in English and Arabic, a short FAQ in the README, links from
  `CONTRIBUTING.md`, and links to Discussions and the FAQ on the "new issue" page.
- Discussions turned on in the repository settings, with GitHub's default categories
  (Announcements, General, Ideas, Polls, Q&A, Show and tell).
- Four opening posts: [Welcome](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/discussions/1) (pinned), [FAQ](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/discussions/2),
  [Show your cards](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/discussions/3), [Ideas and roadmap](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/discussions/4).

Claude did the last two steps in the maintainer's own browser, signed in to the maintainer's
account, because its cloud workspace is not allowed to change repository settings. The posts
therefore carry the maintainer's name, and each one says that Claude helped to write it. No
other account was used, and no user or reply was made up.

### Checked

- The error messages, limits, default values, card types and themes quoted in the FAQ were
  compared with the code, and the main errors were triggered for real.
- Internal links and heading anchors of every Markdown file were checked with a script.
- The FAQ and the four posts were read on GitHub. This showed options such as `--chrome` displayed
  backwards in the Arabic text, which was corrected.
- The Python code did not change, so no new test was written.

### Limits

- The advice about Ubuntu's Snap version of Chromium was not tested.
- The Arabic has not been reviewed by a person as part of this log.
- In the second CI run ([`6fd5c0b`](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/actions/runs/51719575060)), the macOS / Python 3.10 job was
  cancelled twice because GitHub had no machine for it. The nine other jobs passed.

## 2026-12-25: version 0.2.0

- **Model:** Claude Opus 5.6, in the Claude app, working in a cloud workspace.
- **Session:** <https://claude.ai/chat/9843cb7d-2026-3ab3-9e95-da7495847de3> (link given by the
  maintainer; it opens for others only if the conversation is shared).
- **Asked by the maintainer:** fix the known bugs, generate real example images, prepare the PyPI
  package, add tests and CI, add community files, and document the use of Claude. The maintainer
  set the scope and the constraints: no runtime dependency, MIT licence, bilingual README, no
  invented figures, no force-push.

### Produced

| Commits | Content |
| --- | --- |
| `9e37768` | `.gitignore` |
| `1ea08ea` | new `rich()`: bold, escaping, bidi isolation |
| `367f7c7` | JSON validation, safe and unique file names, image paths |
| `72ee6fb` | a layout for each card type, text that shrinks to fit |
| `5891b26` | browser detection on Windows, macOS and Linux |
| `a8120ea` | command line; `make.py` kept as a launcher |
| `cc4c8f8` | `pyproject.toml`, changelog |
| `178ed74`, `2466319` | CI and PyPI publishing workflows |
| `f03f8d2` | 24 gallery images and the scripts that make them |
| `ec29856`, `c1afecb` | README, community files |
| the commits that add this log | `CLAUDE.md`, this file, a README section |

Claude wrote the code, the tests, the documentation and the drawing
`examples/assets/dunes.svg`. Two example cards (`01-hook` and `02-word`) were already there; Claude
added the other six. The gallery images are screenshots made by the tool, not images
from a generative model. The proverb and al-Mutanabbi's verse in the examples are traditional texts.

### Checked

- 49 unit tests pass in the workspace (Linux, Python 3.13, Chrome 159), including tests that
  render real PNG files.
- CI runs the same tests on Linux, macOS and Windows with Python 3.10, 3.12 and 3.14, then builds
  the package and renders the examples from the installed wheel. The results are public:
  [run for `c1afecb`](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/actions/runs/51718300087),
  [all runs](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/actions/workflows/ci.yml).
- `twine check --strict` passes for the sdist and the wheel.
- Claude looked at the gallery and at extra cards with mixed Arabic and Latin text, and corrected
  what it saw, such as a date that broke across two lines.

### Limits

- The Arabic texts and layouts have not been reviewed by a person as part of this log.
- Nothing was run on the maintainer's own computer. Edge and Snap Chromium were not tested.
- The PyPI workflow has never run: the package is not published.
- That the tool comes from LKHAYMA's daily workflow is the maintainer's statement. Claude did not
  verify it, and found no public proof of which posts were made with this code.

### Attribution

- The 12 commits from `9e37768` to `c1afecb` have Claude as their author. They were pushed before
  the co-author trailer was asked for, and history was not rewritten to add it. Later commits
  made with Claude carry `Co-Authored-By: Claude <noreply@anthropic.com>`.
- These commits are signed with the key already configured in Claude's cloud workspace, and GitHub
  shows them as verified. It is not the maintainer's personal signature.

## Before version 0.2.0

The first four commits (`ea8fde8` to `e2ed0fc`) were made outside this session.

> **To be completed by the maintainer:** whether an AI assistant was used for them, and which one.
