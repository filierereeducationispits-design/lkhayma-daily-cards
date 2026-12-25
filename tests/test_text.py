import re
import unittest
from html.parser import HTMLParser

from lkhayma_daily_cards.text import latin_runs, rich


def runs(text):
    return [text[a:b] for a, b in latin_runs(text)]


class WellNested(HTMLParser):
    def __init__(self, page):
        super().__init__()
        self.stack, self.ok = [], True
        self.feed(page)
        self.ok = self.ok and not self.stack

    def handle_starttag(self, tag, attrs):
        if tag != "br":
            self.stack.append(tag)

    def handle_endtag(self, tag):
        self.ok = self.ok and bool(self.stack) and self.stack.pop() == tag


class RichTest(unittest.TestCase):
    def test_empty(self):
        self.assertEqual(rich(""), "")
        self.assertEqual(rich(None), "")

    def test_bold_arabic_keeps_its_tags(self):
        # Regression: the word "strong" itself used to be wrapped in <bdi>.
        self.assertEqual(rich("أهلًا بكم في **الخيمة**"), "أهلًا بكم في <strong>الخيمة</strong>")

    def test_latin_run_is_isolated(self):
        self.assertEqual(rich("لغة Python سهلة"), 'لغة <bdi dir="ltr">Python</bdi> سهلة')

    def test_bold_inside_a_latin_run_keeps_one_run(self):
        self.assertEqual(
            rich("مع Python **3** اليوم"),
            'مع <bdi dir="ltr">Python <strong>3</strong></bdi> اليوم',
        )

    def test_bold_across_arabic_and_latin(self):
        self.assertEqual(
            rich("**لخيمة Tube**"),
            '<strong>لخيمة </strong><bdi dir="ltr"><strong>Tube</strong></bdi>',
        )

    def test_html_is_escaped_and_entities_are_not_split(self):
        self.assertEqual(
            rich("<script>&"),
            '&lt;<bdi dir="ltr">script</bdi>&gt;&amp;',
        )
        self.assertEqual(rich("R&D"), '<bdi dir="ltr">R&amp;D</bdi>')

    def test_unpaired_markers_are_literal(self):
        self.assertEqual(rich("نجمتان ** فقط"), "نجمتان ** فقط")

    def test_only_long_runs_may_wrap(self):
        self.assertNotIn("long", rich("يوم 2026-12-25"))
        self.assertIn('class="long"', rich("a sentence with several English words"))

    def test_newlines(self):
        self.assertEqual(rich("سطر\r\nسطر\nسطر"), "سطر<br>سطر<br>سطر")

    def test_output_is_always_well_nested(self):
        for text in ("**a**ب**c**", "**ا b** c ** د", "a **ب** (c **d) ه**", "**<b>**x"):
            with self.subTest(text):
                page = rich(text)
                self.assertTrue(WellNested(page).ok, page)
                self.assertNotRegex(re.sub(r"<[^<>]*>", "", page), "[<>]")


class LatinRunsTest(unittest.TestCase):
    def test_signs_stay_with_their_run(self):
        for run in ("10%", "@lkhaymatube", "#Python", "+212 600", "C++", "C#", "-5", "2026-12-25",
                    "1,700.50", "https://example.org/a-b", "Café"):
            with self.subTest(run):
                self.assertEqual(runs("قبل %s بعد" % run), [run])

    def test_brackets_are_never_split(self):
        self.assertEqual(runs("لغة Python (3.12) هنا"), ["Python (3.12)"])
        self.assertEqual(runs("صورة (PNG) هنا"), ["(PNG)"])
        self.assertEqual(runs("صورة (بصيغة PNG) هنا"), ["PNG"])
        self.assertEqual(runs("نص PNG (صورة) هنا"), ["PNG"])
        self.assertEqual(runs("(PNG أو JPG)"), ["PNG", "JPG"])

    def test_sentence_punctuation_stays_outside(self):
        self.assertEqual(runs("استعمل Chrome."), ["Chrome"])
        self.assertEqual(runs("Chrome, ثم"), ["Chrome"])

    def test_arabic_has_no_run(self):
        self.assertEqual(runs("نص عربي ١٢٣، (بين قوسين)"), [])
