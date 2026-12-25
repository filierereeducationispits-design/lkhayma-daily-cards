# lkhayma-daily-cards

**English** · [العربية](#بالعربية)

A small open-source Python tool that turns Arabic (RTL) content described in JSON into ready-to-post 1080×1350 PNG cards, rendered with headless Chrome/Chromium. It was extracted from the daily editorial workflow of **LKHAYMA**, an Arabic content channel, and published here so other Arabic creators, teachers and community pages can reuse and improve it.

## What it does

- Renders Arabic text right-to-left with correct bidi handling for mixed Arabic/Latin text and numbers.
- Card types: `hook` (cover), `proverb`, `fact`, `verse`, `quiz`, `word` (vocabulary), `cta`, `image` (full-bleed).
- Three visual themes (`night`, `dawn`, `sand`), automatic headline/body font sizing, brand mark and handle footer.
- No Python dependencies: standard library only, plus a Chrome/Chromium binary.

## Usage

```bash
python3 make.py examples/cards.json --out out
```

Each item in the JSON file becomes one PNG in the output folder. See `examples/cards.json` for the schema (`type`, `theme`, `kicker`, `headline`, `body`, `footer`, `brand`).

Fonts: the templates reference the open fonts **Lalezar** and **El Messiri**. Place `Lalezar.ttf` and `ElMessiri.ttf` in a `fonts/` folder next to `make.py`, or the renderer falls back to system serif fonts. A `mark.png` logo next to `make.py` is optional.

## Status

This is a young, single-maintainer project (first public release: December 2026). It is used in production for LKHAYMA's daily cards. Issues and pull requests are welcome — especially RTL/bidi edge cases, new themes, and tests.

## Roadmap

- Tests for bidi/escaping edge cases and a CI workflow.
- More themes and card types (carousels, quotes with attribution).
- A small gallery of example outputs and Arabic documentation.

## License

MIT — see [LICENSE](LICENSE).

---

## بالعربية

أداة بايثون صغيرة مفتوحة المصدر تحوّل محتوى عربيًا (من اليمين إلى اليسار) موصوفًا بصيغة JSON إلى بطاقات صور PNG بمقاس 1080×1350 جاهزة للنشر، باستخدام متصفح Chrome دون واجهة. استُخرجت من سير العمل التحريري اليومي لقناة **الخيمة**، ونُشرت هنا ليعيد استخدامها صنّاع المحتوى والمعلمون والصفحات المجتمعية العربية ويطوّروها.

### الاستعمال

```bash
python3 make.py examples/cards.json --out out
```

كل عنصر في ملف JSON يتحول إلى صورة PNG في مجلد الإخراج. أنواع البطاقات: غلاف، مثل، معلومة، بيت شعر، سؤال، كلمة، دعوة، صورة كاملة. ثلاثة مظاهر بصرية، وضبط تلقائي لأحجام الخطوط، ودعم صحيح لاتجاه النص المختلط عربي/لاتيني.

الخطوط: تعتمد القوالب على خطي **Lalezar** و**El Messiri** المفتوحين؛ ضعهما في مجلد `fonts/` بجانب `make.py` أو سيستخدم النظام خطوطًا بديلة.

مشروع ناشئ بمطوّر واحد، يُستخدم فعليًا في إنتاج بطاقات الخيمة اليومية. المساهمات مرحب بها. الرخصة: MIT.
