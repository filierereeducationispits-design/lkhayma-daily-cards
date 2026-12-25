import unittest
from pathlib import Path

from lkhayma_daily_cards.cards import THEMES, TYPES, prepare
from lkhayma_daily_cards.template import CSS, PALETTES, card_html, headline_size

from . import ROOT


def page(**fields):
    fields.setdefault("headline", "عنوان")
    cards, _ = prepare([fields], ROOT / "examples")
    return card_html(cards[0])


def luminance(colour):
    channels = [int(colour[i:i + 2], 16) / 255 for i in (1, 3, 5)]
    r, g, b = (c / 12.92 if c <= 0.04045 else ((c + 0.055) / 1.055) ** 2.4 for c in channels)
    return 0.2126 * r + 0.7152 * g + 0.0722 * b


def contrast(a, b):
    low, high = sorted((luminance(a), luminance(b)))
    return (high + 0.05) / (low + 0.05)


class TemplateTest(unittest.TestCase):
    def test_every_type_has_its_own_style(self):
        for ctype in TYPES:
            self.assertRegex(CSS, r"\n\.%s[ :{]" % ctype)

    def test_page_is_rtl_arabic(self):
        self.assertIn('<html lang="ar" dir="rtl">', page())

    def test_themes(self):
        self.assertEqual(set(PALETTES), set(THEMES))
        for theme, colours in PALETTES.items():
            self.assertIn("--bg:" + colours["bg"], page(theme=theme))
            for name in ("ink", "accent", "muted"):
                with self.subTest(theme=theme, colour=name):
                    self.assertGreaterEqual(contrast(colours["bg"], colours[name]), 4.5)

    def test_no_letter_spacing(self):
        # It would pull the joined Arabic letters apart.
        self.assertNotIn("letter-spacing", page(kicker="كلمة"))

    def test_card_text_cannot_inject_markup(self):
        for field in ("kicker", "headline", "body", "footer", "brand"):
            self.assertNotIn("<img", page(**{field: "<img src=x>"}))

    def test_optional_parts_are_left_out(self):
        html = page(brand="")
        for name in ("kicker", "body", "footer", "brand"):
            self.assertNotIn('<div class="%s">' % name, html)

    def test_quiz_options(self):
        html = page(type="quiz", body="واحد\nاثنان")
        self.assertEqual(html.count("<li>"), 2)
        self.assertNotIn("<li>", page(type="quiz", body="سطر واحد"))
        self.assertNotIn("<li>", page(type="fact", body="واحد\nاثنان"))

    def test_paths_become_escaped_file_uris(self):
        card = {"type": "image", "theme": "night", "image": Path("/tmp/a b/\"x'#1&.png")}
        html = card_html(card, mark=Path("/tmp/شعار.png"))
        self.assertIn("a%20b/%22x%27%231%26.png", html)
        self.assertIn("%D8%B4%D8%B9%D8%A7%D8%B1.png", html)
        self.assertEqual(html.count('src="file:///'), 2)

    def test_headline_size_ignores_bold_markers(self):
        self.assertEqual(headline_size("**" + "ا" * 18 + "**"), headline_size("ا" * 18))
        self.assertGreater(headline_size("قصير"), headline_size("طويل " * 20))
