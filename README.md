# lkhayma-daily-cards

[![CI](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/actions/workflows/ci.yml/badge.svg)](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/actions/workflows/ci.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/blob/main/LICENSE)

**English** · [العربية](#بالعربية)

A small open-source Python tool that turns Arabic (RTL) content described in JSON into ready-to-post 1080×1350 PNG cards, rendered with headless Chrome, Chromium or Edge. It comes from the editorial workflow of **LKHAYMA** (لخيمة Tube), an Arabic content channel, and is published here so that other Arabic creators, teachers and community pages can reuse and improve it.

<p>
<img src="https://raw.githubusercontent.com/filierereeducationispits-design/lkhayma-daily-cards/main/docs/gallery/hook-night.png" width="240" alt="hook card">
<img src="https://raw.githubusercontent.com/filierereeducationispits-design/lkhayma-daily-cards/main/docs/gallery/quiz-sand.png" width="240" alt="quiz card">
<img src="https://raw.githubusercontent.com/filierereeducationispits-design/lkhayma-daily-cards/main/docs/gallery/word-dawn.png" width="240" alt="word card">
</p>

## What it does

- Lays out Arabic right-to-left and keeps mixed Latin text and numbers in order: `10%`, `C++`, `@handle`, `Python (3.12)`.
- Eight card types, each with its own layout, in three themes: see the [gallery](#gallery).
- Shrinks long text to fit the card, and warns when it still does not fit.
- Checks the JSON first and reports every mistake with its card number.
- Has no Python dependencies: standard library only, plus a Chrome, Chromium or Edge browser.

## Install

Python 3.10 or newer. The package is **not on PyPI yet**, so install it from GitHub:

```bash
pipx install git+https://github.com/filierereeducationispits-design/lkhayma-daily-cards
# or
pip install git+https://github.com/filierereeducationispits-design/lkhayma-daily-cards
```

Once version 0.2.0 is on PyPI, this will be enough:

```bash
pipx install lkhayma-daily-cards    # or: pip install lkhayma-daily-cards
```

You can also run it from a clone, without installing anything: `python3 make.py` takes the same options as `lkhayma-cards`.

## Usage

```bash
lkhayma-cards cards.json --out out
```

```json
{
  "cards": [
    {
      "name": "01-hook",
      "type": "hook",
      "theme": "night",
      "kicker": "بطاقة اليوم",
      "headline": "أهلًا بكم في **الخيمة**",
      "body": "محتوى عربي يومي: أمثال، كلمات، وأسئلة."
    }
  ]
}
```

Each card becomes one PNG. [`examples/cards.json`](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/blob/main/examples/cards.json) has one card of each type.

| Field | Meaning |
| --- | --- |
| `headline` | Main text. Required, except for `image` cards. |
| `type` | `hook` (cover), `proverb`, `fact` (default), `verse`, `quiz`, `word` (vocabulary), `cta` (call to action), `image` (full-bleed picture) |
| `theme` | `night` (default), `dawn`, `sand` |
| `kicker`, `body`, `footer` | Optional texts. In a `quiz`, a `body` of 2 to 6 lines becomes a list of answers. |
| `brand` | Bottom line, `الخيمة · LKHAYMA` by default. Set your own, or `""` for none. |
| `image` | Picture of an `image` card: a local file, relative to the JSON file |
| `name` | Name of the PNG, without extension. Default: `card-01`, `card-02`… |

In any text, `**bold**` highlights words and `\n` starts a new line.

| Option | Meaning |
| --- | --- |
| `--out DIR` | Output folder (default: `out`) |
| `--chrome PATH` | Browser to use. The `CHROME_BIN` variable works too; otherwise it is found automatically. |
| `--fonts DIR` | Folder with `Lalezar.ttf` and `ElMessiri.ttf` (default: `fonts/` in the current folder) |
| `--mark FILE` | Logo shown next to the brand (default: `mark.png` in the current folder, if present) |
| `--no-sandbox` | Turns off Chrome's sandbox, which some containers need |

### Fonts

The gallery uses two open fonts, [Lalezar](https://fonts.google.com/specimen/Lalezar) and [El Messiri](https://fonts.google.com/specimen/El+Messiri) (SIL Open Font License). They are not included. In a clone, `python3 scripts/fetch_fonts.py` downloads them into `fonts/`. Without them the tool uses the system's serif font, and says so.

### If it does not work

- *Chrome was not found*: give its path with `--chrome` or `CHROME_BIN`.
- *Image missing* with Ubuntu's Snap version of Chromium: Snap apps cannot read `/tmp`. Set `TMPDIR` to a folder in your home, or use Google Chrome.

## Gallery

Real output of [`examples/cards.json`](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/blob/main/examples/cards.json), made by [`scripts/build_gallery.py`](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/blob/main/scripts/build_gallery.py).

| | `night` | `dawn` | `sand` |
| --- | --- | --- | --- |
| `hook` | <img src="https://raw.githubusercontent.com/filierereeducationispits-design/lkhayma-daily-cards/main/docs/gallery/hook-night.png" width="200" alt="hook card, night theme"> | <img src="https://raw.githubusercontent.com/filierereeducationispits-design/lkhayma-daily-cards/main/docs/gallery/hook-dawn.png" width="200" alt="hook card, dawn theme"> | <img src="https://raw.githubusercontent.com/filierereeducationispits-design/lkhayma-daily-cards/main/docs/gallery/hook-sand.png" width="200" alt="hook card, sand theme"> |
| `proverb` | <img src="https://raw.githubusercontent.com/filierereeducationispits-design/lkhayma-daily-cards/main/docs/gallery/proverb-night.png" width="200" alt="proverb card, night theme"> | <img src="https://raw.githubusercontent.com/filierereeducationispits-design/lkhayma-daily-cards/main/docs/gallery/proverb-dawn.png" width="200" alt="proverb card, dawn theme"> | <img src="https://raw.githubusercontent.com/filierereeducationispits-design/lkhayma-daily-cards/main/docs/gallery/proverb-sand.png" width="200" alt="proverb card, sand theme"> |
| `fact` | <img src="https://raw.githubusercontent.com/filierereeducationispits-design/lkhayma-daily-cards/main/docs/gallery/fact-night.png" width="200" alt="fact card, night theme"> | <img src="https://raw.githubusercontent.com/filierereeducationispits-design/lkhayma-daily-cards/main/docs/gallery/fact-dawn.png" width="200" alt="fact card, dawn theme"> | <img src="https://raw.githubusercontent.com/filierereeducationispits-design/lkhayma-daily-cards/main/docs/gallery/fact-sand.png" width="200" alt="fact card, sand theme"> |
| `verse` | <img src="https://raw.githubusercontent.com/filierereeducationispits-design/lkhayma-daily-cards/main/docs/gallery/verse-night.png" width="200" alt="verse card, night theme"> | <img src="https://raw.githubusercontent.com/filierereeducationispits-design/lkhayma-daily-cards/main/docs/gallery/verse-dawn.png" width="200" alt="verse card, dawn theme"> | <img src="https://raw.githubusercontent.com/filierereeducationispits-design/lkhayma-daily-cards/main/docs/gallery/verse-sand.png" width="200" alt="verse card, sand theme"> |
| `quiz` | <img src="https://raw.githubusercontent.com/filierereeducationispits-design/lkhayma-daily-cards/main/docs/gallery/quiz-night.png" width="200" alt="quiz card, night theme"> | <img src="https://raw.githubusercontent.com/filierereeducationispits-design/lkhayma-daily-cards/main/docs/gallery/quiz-dawn.png" width="200" alt="quiz card, dawn theme"> | <img src="https://raw.githubusercontent.com/filierereeducationispits-design/lkhayma-daily-cards/main/docs/gallery/quiz-sand.png" width="200" alt="quiz card, sand theme"> |
| `word` | <img src="https://raw.githubusercontent.com/filierereeducationispits-design/lkhayma-daily-cards/main/docs/gallery/word-night.png" width="200" alt="word card, night theme"> | <img src="https://raw.githubusercontent.com/filierereeducationispits-design/lkhayma-daily-cards/main/docs/gallery/word-dawn.png" width="200" alt="word card, dawn theme"> | <img src="https://raw.githubusercontent.com/filierereeducationispits-design/lkhayma-daily-cards/main/docs/gallery/word-sand.png" width="200" alt="word card, sand theme"> |
| `cta` | <img src="https://raw.githubusercontent.com/filierereeducationispits-design/lkhayma-daily-cards/main/docs/gallery/cta-night.png" width="200" alt="cta card, night theme"> | <img src="https://raw.githubusercontent.com/filierereeducationispits-design/lkhayma-daily-cards/main/docs/gallery/cta-dawn.png" width="200" alt="cta card, dawn theme"> | <img src="https://raw.githubusercontent.com/filierereeducationispits-design/lkhayma-daily-cards/main/docs/gallery/cta-sand.png" width="200" alt="cta card, sand theme"> |
| `image` | <img src="https://raw.githubusercontent.com/filierereeducationispits-design/lkhayma-daily-cards/main/docs/gallery/image-night.png" width="200" alt="image card, night theme"> | <img src="https://raw.githubusercontent.com/filierereeducationispits-design/lkhayma-daily-cards/main/docs/gallery/image-dawn.png" width="200" alt="image card, dawn theme"> | <img src="https://raw.githubusercontent.com/filierereeducationispits-design/lkhayma-daily-cards/main/docs/gallery/image-sand.png" width="200" alt="image card, sand theme"> |

## FAQ

- **Is it on PyPI?** Not yet: install it from GitHub, as shown above.
- **Why do my cards look different from the gallery?** The two fonts are probably missing: see [Fonts](#fonts).
- **Can I mix Arabic with Latin words, numbers and links?** Yes, just type them.
- **Can I use it commercially?** Yes, under the MIT licence.

More answers, including error messages, are in the [full FAQ](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/blob/main/docs/FAQ.md). Ask anything else in [Discussions](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/discussions), and report bugs in [Issues](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/issues/new/choose).

## Real-world use

According to its maintainer, this tool was extracted from the workflow of **لخيمة Tube (Lkhayma Tube)**. What can be checked:

- The channel is public: [YouTube](https://www.youtube.com/@lkhaymatube), [Instagram](https://www.instagram.com/lkhaymatube), [TikTok](https://www.tiktok.com/@lkhayma_tube).
- The channel posts Arabic image cards in the same 1080×1350 format, for example on 23 December 2026: [a question of the day](https://www.instagram.com/p/DhTR22fFrd0/) and [a true-or-false card](https://www.facebook.com/122095444845591361/posts/122102249439591361).

What cannot be checked from public sources: whether those two posts were made with this code. They are older than this repository.

> **To be completed by the maintainer:** links to posts rendered with this version, and any other page or class that uses the tool.

No audience or download figures are given, because none have been verified.

## Built with Claude

Version 0.2.0 was made with Claude (Opus 5.6, by Anthropic), at the maintainer's request and within the limits the maintainer set. Claude's part:

- the fix for bold text and for mixed Arabic and Latin order;
- input checks, safe file names, and browser detection on Windows, macOS and Linux;
- the eight card layouts and the text that shrinks to fit;
- the tests, the CI, the Python package and the gallery;
- this documentation.

The [usage log](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/blob/main/docs/CLAUDE_USAGE.md) says what was checked and what was not. [CLAUDE.md](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/blob/main/CLAUDE.md) holds the rules for AI assistants working here. [Original session](https://claude.ai/chat/9843cb7d-2026-3ab3-9e95-da7495847de3) (opens only if the conversation is shared).

## Status and roadmap

A young project with one maintainer, first published in December 2026. Next steps:

- [ ] First release on PyPI
- [ ] Custom themes from the JSON file
- [ ] Other formats: 1080×1080 and 1080×1920
- [ ] Carousels: several numbered cards from one entry

Issues and pull requests are welcome, especially about RTL and bidi edge cases: see [CONTRIBUTING.md](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/blob/main/CONTRIBUTING.md), the [code of conduct](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/blob/main/CODE_OF_CONDUCT.md), the [security policy](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/blob/main/SECURITY.md) and the [changelog](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/blob/main/CHANGELOG.md).

## License

MIT: see [LICENSE](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/blob/main/LICENSE).

---

<div dir="rtl">

## بالعربية

أداة بايثون صغيرة مفتوحة المصدر، تحوّل محتوى عربيًا مكتوبًا بصيغة JSON إلى بطاقات صور PNG بمقاس 1080×1350 جاهزة للنشر، باستخدام متصفح Chrome أو Chromium أو Edge دون واجهة. استُخرجت من سير العمل التحريري لقناة **لخيمة Tube**، ونُشرت هنا ليستفيد منها صنّاع المحتوى والمعلمون والصفحات المجتمعية العربية ويطوّروها.

### ماذا تفعل؟

- تكتب العربية من اليمين إلى اليسار، وتحافظ على ترتيب الكلمات اللاتينية والأرقام داخل الجملة.
- ثمانية أنواع من البطاقات، لكل نوع تصميمه، وثلاثة مظاهر: [شاهد المعرض](#gallery).
- تصغّر النص الطويل ليناسب البطاقة، وتنبّهك إن لم يتّسع له المكان.
- تفحص ملف JSON أولًا، وتعرض كل الأخطاء مع رقم البطاقة.
- لا تحتاج إلى أي مكتبة بايثون إضافية.

### التثبيت

تحتاج إلى بايثون 3.10 أو أحدث. الحزمة **غير منشورة على PyPI بعد**، فثبّتها من GitHub:

</div>

```bash
pipx install git+https://github.com/filierereeducationispits-design/lkhayma-daily-cards
```

<div dir="rtl">

وبعد نشر الإصدار 0.2.0 على PyPI يكفي الأمر:

</div>

```bash
pipx install lkhayma-daily-cards
```

<div dir="rtl">

### الاستعمال

</div>

```bash
lkhayma-cards cards.json --out out
```

<div dir="rtl">

ويمكنك تشغيلها من نسخة المستودع دون تثبيت: `python3 make.py examples/cards.json --out out`.

كل بطاقة في الملف تصير صورة PNG. الحقول:

| الحقل | معناه |
| --- | --- |
| `headline` | النص الرئيسي، وهو إلزامي إلا في بطاقة `image` |
| `type` | غلاف `hook`، مثل `proverb`، معلومة `fact`، بيت شعر `verse`، سؤال `quiz`، كلمة `word`، دعوة `cta`، صورة كاملة `image` |
| `theme` | ليل `night`، فجر `dawn`، رمل `sand` |
| `kicker` و`body` و`footer` | نصوص اختيارية. في بطاقة السؤال، يتحول `body` المكوّن من سطرين إلى ستة أسطر إلى قائمة أجوبة |
| `brand` | السطر الأخير. ضع اسم صفحتك، أو <code dir="ltr">""</code> لحذفه |
| `image` | صورة محلية، ومسارها منسوب إلى ملف JSON |
| `name` | اسم ملف الصورة دون امتداد |

ضع الكلمة بين <code dir="ltr">&#42;&#42;</code> لإبرازها، واستعمل <code dir="ltr">\n</code> لبدء سطر جديد.

الخطوط: صُنع المعرض بخطي **Lalezar** و**El Messiri** المفتوحين، وهما غير مرفقين. نزّلهما بالأمر `python3 scripts/fetch_fonts.py`، وإلا استعملت الأداة خط النظام ونبّهتك إلى ذلك.

### أسئلة شائعة

- **هل الأداة على PyPI؟** ليس بعد: ثبّتها من GitHub كما سبق.
- **لماذا تختلف بطاقاتي عن المعرض؟** الأرجح أن الخطين ناقصان.
- **هل يمكن مزج العربية بكلمات لاتينية وأرقام وروابط؟** نعم، اكتبها كما هي.
- **هل يمكن استعمالها تجاريًا؟** نعم، وفق رخصة MIT.

تجد بقية الأجوبة ورسائل الخطأ في [صفحة الأسئلة الشائعة](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/blob/main/docs/FAQ.md). ولأي سؤال آخر استعمل [النقاشات](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/discussions)، وأبلغ عن الأخطاء في [Issues](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/issues/new/choose).

### الاستعمال الفعلي

يفيد المشرف على المشروع بأن الأداة استُخرجت من سير عمل قناة [لخيمة Tube](https://www.youtube.com/@lkhaymatube). والقناة عمومية، وتنشر بطاقات عربية بالمقاس نفسه، مثل [سؤال اليوم](https://www.instagram.com/p/DhTR22fFrd0/) في 23 دجنبر 2026. لا يمكن التحقق من المصادر العمومية إن كان هذا المنشور قد صُنع بهذه الشيفرة، فهو أقدم من المستودع. ولا نذكر أي أرقام عن الجمهور أو التنزيلات لأنها غير موثّقة.

> **يكمله المشرف على المشروع:** روابط منشورات صُنعت بهذا الإصدار.

### صُنع بمساعدة Claude

أُنجز الإصدار 0.2.0 بمساعدة Claude (نموذج Opus 5.6 من Anthropic)، بطلب من المشرف على المشروع وضمن الشروط التي وضعها. وشمل عمل Claude:

- إصلاح النص البارز وترتيب العربية مع الكلمات اللاتينية.
- فحص المدخلات، وأسماء ملفات آمنة، والعثور على المتصفح في Windows وmacOS وLinux.
- تصاميم البطاقات الثمانية، وتصغير النص ليناسب البطاقة.
- الاختبارات، والتكامل المستمر، وحزمة بايثون، والمعرض، وهذا التوثيق.

يبيّن [سجل الاستعمال](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/blob/main/docs/CLAUDE_USAGE.md) ما جرى التحقق منه وما لم يُتحقق منه، ويضم [CLAUDE.md](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/blob/main/CLAUDE.md) قواعد عمل المساعدات الذكية في هذا المستودع. [الجلسة الأصلية](https://claude.ai/chat/9843cb7d-2026-3ab3-9e95-da7495847de3) (لا تُفتح إلا إذا كانت المحادثة مشارَكة).

### المساهمة

مشروع ناشئ بمشرف واحد، والمساهمات مرحّب بها: راجع [دليل المساهمة](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/blob/main/CONTRIBUTING.md). الرخصة: MIT.

</div>
