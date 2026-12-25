# FAQ · أسئلة شائعة

**English** · [العربية](#بالعربية)

Answers checked against version 0.2.0 on `main`. See also the
[README](../README.md), [how to contribute](../CONTRIBUTING.md) and
[how Claude is used in this project](CLAUDE_USAGE.md).

- [Installation](#installation): [how to install](#how-do-i-install-it) · [PyPI](#why-does-pip-install-lkhayma-daily-cards-fail) · [Python version](#which-python-version-do-i-need) · [browser not found](#it-says-that-chrome-was-not-found) · [fonts](#my-cards-do-not-look-like-the-gallery)
- [Writing cards](#writing-cards): [types and themes](#which-card-types-and-themes-are-there) · [bold](#how-do-i-highlight-a-word) · [Latin text and links](#can-i-mix-latin-words-numbers-or-links-with-arabic) · [pictures](#where-does-it-look-for-my-picture) · [brand](#how-do-i-remove-or-replace-الخيمة--lkhayma)
- [Errors and limits](#errors-and-limits): [messages](#what-does-this-error-mean) · [same name](#two-cards-have-the-same-name-is-one-lost) · [long text](#what-happens-when-my-text-is-too-long) · [size](#can-i-change-the-size)
- [Licence and help](#licence-and-help): [commercial use](#can-i-use-it-commercially) · [questions and bugs](#where-do-i-ask-a-question-or-report-a-bug) · [contributing](#how-can-i-contribute)

## Installation

### How do I install it?

From GitHub, for now. You need Python, Git and a Chrome, Chromium or Edge browser:

```bash
pipx install git+https://github.com/filierereeducationispits-design/lkhayma-daily-cards
lkhayma-cards cards.json --out out
```

`pip install git+https://…` works too. Or run it from a clone, without installing anything:

```bash
git clone https://github.com/filierereeducationispits-design/lkhayma-daily-cards
cd lkhayma-daily-cards
python3 make.py examples/cards.json --out out
```

On Windows, the command may be `python` or `py` instead of `python3`.

### Why does `pip install lkhayma-daily-cards` fail?

Because the package is not on PyPI yet. Install it from GitHub, as above. The README will say
when that changes.

### Which Python version do I need?

Python 3.10 or newer. The automatic tests use 3.10, 3.12 and 3.14 on Linux, macOS and Windows.
There is no other Python package to install.

### It says that Chrome was not found

The tool looks for Chrome, Chromium and Edge in your `PATH` and in the usual folders. If yours
is somewhere else, give its path:

```bash
lkhayma-cards cards.json --chrome "/path/to/chrome"
```

or set the `CHROME_BIN` environment variable. `--chrome` comes first, then `CHROME_BIN`. If the
path you give is wrong, the tool stops: it does not pick another browser silently.

If the browser is found but the image is missing, and you use Ubuntu's Snap version of
Chromium: Snap apps cannot read `/tmp`. Set `TMPDIR` to a folder in your home, or use Google Chrome.

### My cards do not look like the gallery

The gallery uses two open fonts, Lalezar and El Messiri, which are not included. Without them
the tool prints this warning and uses your system's serif font, so the result changes from one
computer to another:

```text
warning: Lalezar.ttf and ElMessiri.ttf not found, using system fonts (see --fonts)
```

- In a clone, run `python3 scripts/fetch_fonts.py`.
- Otherwise, download [Lalezar](https://fonts.google.com/specimen/Lalezar) and
  [El Messiri](https://fonts.google.com/specimen/El+Messiri), name the files `Lalezar.ttf` and
  `ElMessiri.ttf`, and put them in a `fonts` folder where you run the command, or in any folder
  given with `--fonts`.

## Writing cards

### Which card types and themes are there?

Eight types: `hook` (cover), `proverb`, `fact` (default), `verse`, `quiz`, `word`, `cta` (call to
action) and `image` (full-bleed picture). Three themes: `night` (default), `dawn` and `sand`. Every
type works with every theme: see the
[gallery](https://github.com/filierereeducationispits-design/lkhayma-daily-cards#gallery).

In a `quiz`, a `body` of 2 to 6 lines becomes a list of answers.

### How do I highlight a word?

Put it between two pairs of asterisks: `"headline": "أهلًا بكم في **الخيمة**"`. The word takes the
theme's accent colour (it is underlined in the headline of a `cta` card). Both pairs must be on the
same line. For a new line, write `\n` in the JSON. No other Markdown and no HTML is read: it is
shown as plain text.

### Can I mix Latin words, numbers or links with Arabic?

Yes, just type them. The tool finds each Latin or number run and keeps it in order, with its
signs: `10%`, `C++`, `@handle`, `+212 600`, `Python (3.12)`, `https://example.org/a-b`. Runs of up
to 24 characters stay on one line; longer ones, such as long links, may wrap. Links are only text:
nobody can click on a picture.

If a mixed sentence comes out in the wrong order, please
[report it](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/issues/new/choose)
with the exact text.

### Where does it look for my picture?

A relative `image` path starts from the folder of the **JSON file**, not from the folder where you
run the command. With `posts/cards.json` and `"image": "photos/a.jpg"`, the picture is
`posts/photos/a.jpg`. Absolute paths work. URLs do not: download the picture first. The field is
only used by cards of type `image`.

### How do I remove or replace "الخيمة · LKHAYMA"?

It is only the default. Set `"brand": "your page"` on each card, or `"brand": ""` for none. A logo
can be added with `--mark logo.png`.

## Errors and limits

### What does this error mean?

The whole file is checked before anything is drawn. If there is an error, no card is made, and all
the errors are listed with their card number.

| Message | What to do |
| --- | --- |
| `unknown type "hok"` or `unknown theme "neon"` | Use one of the names listed in the message. |
| `"headline" is required` | Add a `headline`. Only `image` cards can do without one. |
| `invalid name "../a"` | `name` is a file name, not a path. It cannot hold `/ \ : * ? " < > \|`, start or end with a dot, have spaces around it, or be a name that Windows reserves, such as `CON`. |
| `image file not found` | Check the path shown in the message. |
| `"image" must be a local file, not a URL` | Download the picture and give its path. |
| `is not valid JSON … (line 4, column 2)` | Look at that line for a missing comma or quotation mark. |
| `warning: … unknown field "titel" is ignored` | Not an error, but probably a typing mistake. |

The exit code is 0 when the cards are made, 1 when drawing fails and 2 when the input is wrong.

### Two cards have the same name: is one lost?

No. The second is saved as `name-2`, with a warning. Cards with no name are called `card-01`,
`card-02` and so on. A file from an earlier run is replaced.

### What happens when my text is too long?

The headline and body shrink until everything fits, down to 55% of their size. If that is not enough,
the card is still made, its text is cut, and you get a warning:
`the text is too long for the card and is cut; shorten it`.

### Can I change the size?

Not yet. Every card is a 1080×1350 PNG. There is also no way yet to define your own theme or to
make a carousel from one entry. These ideas are in the
[roadmap](https://github.com/filierereeducationispits-design/lkhayma-daily-cards#status-and-roadmap),
with no date. The tool makes images only, and does not post them anywhere.

## Licence and help

### Can I use it commercially?

Yes. The code is under the [MIT licence](../LICENSE), which allows commercial use, changes and
redistribution, as long as copies of the code keep the copyright and licence notice. The two
suggested fonts have their own licence, the SIL Open Font License. You are responsible for the
rights to the texts and pictures that you put on your cards. This is a summary, not legal advice.

### Where do I ask a question or report a bug?

- A question, an idea, or cards to show:
  [Discussions](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/discussions).
- A bug: [Issues](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/issues/new/choose),
  with the smallest JSON that shows it.
- A security problem: see the [security policy](../SECURITY.md), not a public message.

One person maintains the project, so no reply time is promised.

### How can I contribute?

Read [CONTRIBUTING.md](../CONTRIBUTING.md). Bidi bugs with the exact text, themes and corrections
to the Arabic are especially useful. AI assistants should follow [CLAUDE.md](../CLAUDE.md).

---

<div dir="rtl">

## بالعربية

أجوبة جرى التحقق منها على الإصدار 0.2.0 في الفرع `main`. راجع أيضًا [الصفحة الرئيسية](../README.md) و[دليل المساهمة](../CONTRIBUTING.md) و[سجل استعمال Claude في المشروع](CLAUDE_USAGE.md).

### كيف أثبّت الأداة؟

من GitHub حاليًا. تحتاج إلى بايثون وGit ومتصفح Chrome أو Chromium أو Edge:

</div>

```bash
pipx install git+https://github.com/filierereeducationispits-design/lkhayma-daily-cards
lkhayma-cards cards.json --out out
```

<div dir="rtl">

ويمكنك تشغيلها من نسخة المستودع دون تثبيت: `python3 make.py examples/cards.json --out out`. في Windows قد يكون الأمر `python` أو `py` بدل `python3`.

### لماذا يفشل الأمر `pip install lkhayma-daily-cards`؟

لأن الحزمة غير منشورة على PyPI بعد. ثبّتها من GitHub كما سبق، وسنذكر ذلك في الصفحة الرئيسية حين يتغيّر.

### أي إصدار من بايثون أحتاج؟

الإصدار 3.10 أو أحدث، دون أي حزمة إضافية. تُجرى الاختبارات الآلية على 3.10 و3.12 و3.14 في Linux وmacOS وWindows.

### تقول الأداة إنها لم تجد Chrome

تبحث الأداة عن Chrome وChromium وEdge في الأماكن المعتادة. إن كان متصفحك في مكان آخر فحدّد مساره بالخيار <code dir="ltr">--chrome</code> أو بالمتغيّر `CHROME_BIN`. وللخيار <code dir="ltr">--chrome</code> الأولوية. وإن كان المسار خاطئًا تتوقف الأداة ولا تختار متصفحًا آخر دون علمك.

وإن وُجد المتصفح ولم تظهر الصورة، وكنت تستعمل نسخة Snap من Chromium في Ubuntu، فهي لا تستطيع قراءة المجلد <code dir="ltr">/tmp</code>. اجعل المتغيّر `TMPDIR` مجلدًا داخل مجلدك الشخصي، أو استعمل Google Chrome.

### بطاقاتي لا تشبه المعرض

صُنع المعرض بخطي Lalezar وEl Messiri المفتوحين، وهما غير مرفقين. من دونهما تنبّهك الأداة وتستعمل خط النظام، فيختلف الشكل من حاسوب إلى آخر.

- في نسخة المستودع: شغّل `python3 scripts/fetch_fonts.py`.
- في غيرها: نزّل [Lalezar](https://fonts.google.com/specimen/Lalezar) و[El Messiri](https://fonts.google.com/specimen/El+Messiri)، وسمّ الملفين `Lalezar.ttf` و`ElMessiri.ttf`، وضعهما في مجلد `fonts` حيث تشغّل الأمر، أو في أي مجلد تحدده بالخيار <code dir="ltr">--fonts</code>.

### ما أنواع البطاقات والمظاهر المتاحة؟

ثمانية أنواع: غلاف `hook`، مثل `proverb`، معلومة `fact` (النوع الافتراضي)، بيت شعر `verse`، سؤال `quiz`، كلمة `word`، دعوة `cta`، صورة كاملة `image`. وثلاثة مظاهر: ليل `night` (الافتراضي)، فجر `dawn`، رمل `sand`. وكل نوع يعمل مع كل مظهر.

في بطاقة السؤال، يتحول `body` المكوّن من سطرين إلى ستة أسطر إلى قائمة أجوبة.

### كيف أُبرز كلمة؟

ضعها بين نجمتين ونجمتين، هكذا: <code dir="ltr">&#42;&#42;الخيمة&#42;&#42;</code>، في السطر نفسه. تأخذ الكلمة لون المظهر البارز، ويوضع تحتها خط في عنوان بطاقة `cta`. ولبدء سطر جديد اكتب <code dir="ltr">\n</code> داخل JSON. أما بقية رموز Markdown ووسوم HTML فتظهر نصًا عاديًا.

### هل يمكن مزج العربية بكلمات لاتينية أو أرقام أو روابط؟

نعم، اكتبها كما هي. تحافظ الأداة على ترتيبها مع رموزها، مثل <code dir="ltr">10%</code> و<code dir="ltr">C++</code> و<code dir="ltr">@handle</code> و`https://example.org/a-b`. تبقى المقاطع التي لا تتجاوز 24 حرفًا في سطر واحد، وقد تنقسم المقاطع الأطول، كالروابط الطويلة، على سطرين. والرابط في الصورة نص فقط، ولا يمكن النقر عليه.

إن ظهرت جملة بترتيب خاطئ فـ[أبلغنا](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/issues/new/choose) مع النص نفسه.

### أين تبحث الأداة عن صورتي؟

يبدأ المسار النسبي في الحقل `image` من مجلد **ملف JSON**، لا من المجلد الذي تشغّل منه الأمر. المسارات الكاملة مقبولة، أما روابط الإنترنت فلا: نزّل الصورة أولًا. ولا يُستعمل هذا الحقل إلا في بطاقات `image`.

### كيف أحذف «الخيمة · LKHAYMA» أو أغيّرها؟

هي القيمة الافتراضية فقط. اكتب في كل بطاقة <code dir="ltr">"brand": "اسم صفحتك"</code>، أو <code dir="ltr">"brand": ""</code> لحذفها. ويمكن إضافة شعار بالخيار <code dir="ltr">--mark logo.png</code>.

### ما معنى رسالة الخطأ؟

تفحص الأداة الملف كله قبل الرسم. فإن وُجد خطأ لا تُصنع أي بطاقة، وتُعرض كل الأخطاء مع رقم البطاقة.

| الرسالة | الحل |
| --- | --- |
| `unknown type` أو `unknown theme` | استعمل أحد الأسماء المذكورة في الرسالة |
| <code dir="ltr">"headline" is required</code> | أضف العنوان `headline`. وحدها بطاقات `image` تستغني عنه |
| `invalid name` | الحقل `name` اسم ملف وليس مسارًا. لا يقبل الشرطة المائلة ولا الرموز الخاصة، ولا نقطة في أوله أو آخره |
| `image file not found` | تحقّق من المسار الظاهر في الرسالة |
| `must be a local file, not a URL` | نزّل الصورة وحدّد مسارها |
| `is not valid JSON` | راجع السطر المذكور: قد تنقص فاصلة أو علامة اقتباس |
| `unknown field … is ignored` | تنبيه فقط، وغالبًا هو خطأ في كتابة اسم الحقل |

### لبطاقتين الاسم نفسه، فهل تضيع إحداهما؟

لا. تُحفظ الثانية باسم ينتهي بـ<code dir="ltr">-2</code> مع تنبيه. والبطاقات التي لا اسم لها تُسمّى `card-01` و`card-02` وهكذا. أما الملفات الناتجة عن تشغيل سابق فتُستبدل.

### ماذا يحدث إن كان النص طويلًا جدًا؟

يصغر العنوان والنص حتى يتّسع لهما المكان، إلى حدود 55% من حجمهما. فإن لم يكفِ ذلك تُصنع البطاقة بنص مقطوع، مع تنبيه يطلب منك اختصاره.

### هل يمكن تغيير المقاس؟

ليس بعد. كل بطاقة صورة PNG بمقاس 1080×1350. ولا يمكن بعد تعريف مظهر خاص بك ولا صنع بطاقات متسلسلة من عنصر واحد. هذه أفكار مذكورة في [خارطة الطريق](https://github.com/filierereeducationispits-design/lkhayma-daily-cards#status-and-roadmap) دون موعد محدد. والأداة تصنع الصور فقط ولا تنشرها.

### هل يمكن استعمالها تجاريًا؟

نعم. تسمح [رخصة MIT](../LICENSE) بالاستعمال التجاري والتعديل وإعادة التوزيع، بشرط إبقاء نص الرخصة وحقوق النشر في نسخ الشيفرة. وللخطين المقترحين رخصتهما الخاصة، وهي SIL Open Font License. وأنت المسؤول عن حقوق النصوص والصور التي تضعها في بطاقاتك. هذا ملخص وليس استشارة قانونية.

### أين أطرح سؤالًا أو أبلّغ عن خطأ؟

- سؤال أو فكرة أو بطاقات تريد عرضها: [النقاشات](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/discussions).
- خطأ في الأداة: [Issues](https://github.com/filierereeducationispits-design/lkhayma-daily-cards/issues/new/choose)، مع أصغر ملف JSON يُظهره.
- مشكلة أمنية: راجع [سياسة الأمان](../SECURITY.md)، ولا تنشرها علنًا.

يشرف على المشروع شخص واحد، فلا نعد بأجل محدد للرد.

### كيف أساهم؟

اقرأ [دليل المساهمة](../CONTRIBUTING.md). ومن أنفع المساهمات: أخطاء ترتيب النص المختلط مع النص نفسه، والمظاهر الجديدة، وتصحيح العربية.

</div>
