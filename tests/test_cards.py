import json
import tempfile
import unittest
from pathlib import Path

from lkhayma_daily_cards.cards import CardError, load, name_problem, prepare

from . import ROOT


def card(**fields):
    return {"headline": "عنوان", **fields}


class PrepareTest(unittest.TestCase):
    def assertProblem(self, data, *fragments):
        with self.assertRaises(CardError) as caught:
            prepare(data, ROOT)
        for fragment in fragments:
            self.assertIn(fragment, str(caught.exception))

    def test_list_and_object_forms(self):
        for data in ([card()], {"cards": [card()]}):
            cards, warnings = prepare(data, ROOT)
            self.assertEqual(warnings, [])
            self.assertEqual(
                cards, [{"type": "fact", "theme": "night", "headline": "عنوان", "name": "card-01"}]
            )

    def test_structure_errors(self):
        self.assertProblem({"card": []}, '"cards"')
        self.assertProblem({"cards": {}}, "list")
        self.assertProblem("text", "list")
        self.assertProblem([], "no cards")
        self.assertProblem([["a"]], "card 1", "object")

    def test_unknown_type_and_theme(self):
        self.assertProblem([card(type="hok")], 'unknown type "hok"', "proverb")
        self.assertProblem([card(theme="neon")], 'unknown theme "neon"', "sand")
        self.assertProblem([card(type=["hook"])], "unknown type")

    def test_headline_required(self):
        for bad in ({}, {"headline": ""}, {"headline": "  "}, {"headline": None}):
            self.assertProblem([bad], '"headline" is required')

    def test_text_fields_must_be_text(self):
        self.assertProblem([card(body=["a"])], '"body" must be text')
        self.assertProblem([card(footer=True)], '"footer" must be text')
        self.assertEqual(prepare([card(body=2026)], ROOT)[0][0]["body"], "2026")

    def test_every_problem_is_reported_at_once(self):
        with self.assertRaises(CardError) as caught:
            prepare([card(type="x"), {}, card(theme="y")], ROOT)
        self.assertEqual(len(caught.exception.problems), 3)

    def test_unknown_field_is_a_warning(self):
        self.assertIn('"titel"', prepare([card(titel="x")], ROOT)[1][0])

    def test_image_cards(self):
        base = ROOT / "examples"
        cards, _ = prepare([{"type": "image", "image": "assets/dunes.svg"}], base)
        self.assertEqual(cards[0]["image"], (base / "assets/dunes.svg").resolve())
        self.assertProblem([{"type": "image"}], '"image" is required')
        self.assertProblem([{"type": "image", "image": "nope.png"}], "not found")
        self.assertProblem([{"type": "image", "image": "https://example.org/a.png"}], "local file")
        self.assertIn("only used", prepare([card(image="a.png")], base)[1][0])


class NamesTest(unittest.TestCase):
    def names(self, *cards):
        prepared, warnings = prepare(list(cards), ROOT)
        return [c["name"] for c in prepared], warnings

    def test_unsafe_names(self):
        for name in ("../x", "a/b", "a\\b", "/etc/x", "C:x", "..", ".", ".hidden", "", " a", "a.",
                     "a\nb", "a\0", "CON", "nul.txt", 5, "ا" * 101):
            with self.subTest(name=name):
                self.assertIsNotNone(name_problem(name))
                with self.assertRaises(CardError):
                    prepare([card(name=name)], ROOT)

    def test_safe_names(self):
        for name in ("01-hook", "بطاقة اليوم", "v1.2", "console"):
            self.assertIsNone(name_problem(name))

    def test_duplicates_are_numbered_with_a_warning(self):
        names, warnings = self.names(card(name="a"), card(name="A"), card(name="a-2"), card(name="a"))
        self.assertEqual(names, ["a", "A-3", "a-2", "a-4"])
        self.assertEqual(len(warnings), 2)

    def test_automatic_names_avoid_given_ones(self):
        names, warnings = self.names(card(), card(name="card-01"))
        self.assertEqual(names, ["card-01-2", "card-01"])
        self.assertEqual(warnings, [])


class LoadTest(unittest.TestCase):
    def load(self, content):
        with tempfile.TemporaryDirectory() as tmp:
            path = Path(tmp, "cards.json")
            path.write_bytes(content)
            return load(path)

    def test_byte_order_mark_is_accepted(self):
        self.assertEqual(len(self.load(b"\xef\xbb\xbf" + json.dumps([card()]).encode())[0]), 1)

    def test_syntax_error_has_a_position(self):
        with self.assertRaisesRegex(CardError, "line 2"):
            self.load(b"[\n{]")

    def test_not_utf8(self):
        with self.assertRaisesRegex(CardError, "UTF-8"):
            self.load(b"\xff\xfe\x00")

    def test_missing_file(self):
        with self.assertRaisesRegex(CardError, "cannot read"):
            load("does-not-exist.json")
