"""Load and validate the JSON input."""
import json
import re
import unicodedata
from pathlib import Path

THEMES = ("night", "dawn", "sand")
TYPES = ("hook", "proverb", "fact", "verse", "quiz", "word", "cta", "image")
TEXT_FIELDS = ("kicker", "headline", "body", "footer", "brand")
FIELDS = ("name", "type", "theme", "image") + TEXT_FIELDS

_BAD_NAME_CHARS = re.compile(r'[<>:"/\\|?*\x00-\x1f\x7f]')
_WINDOWS_RESERVED = re.compile(r"(?i)^(con|prn|aux|nul|com[0-9]|lpt[0-9])(\.|$)")


class CardError(ValueError):
    """The input cannot be rendered; ``problems`` lists every reason."""

    def __init__(self, problems):
        self.problems = [problems] if isinstance(problems, str) else list(problems)
        super().__init__("\n".join(self.problems))


def name_problem(name):
    """Say why ``name`` is not a safe file name, or return None."""
    if not isinstance(name, str) or not name.strip():
        return "must be a non-empty string"
    if _BAD_NAME_CHARS.search(name):
        return "must be a plain file name, without / \\ : * ? \" < > | or control characters"
    if name.startswith(".") or name != name.strip() or name.endswith("."):
        return "must not start with a dot, end with a dot, or have spaces around it"
    if _WINDOWS_RESERVED.match(name):
        return "is a reserved file name on Windows"
    if len(name.encode("utf-8")) > 200:
        return "is too long (200 bytes at most)"
    return None


def load(path):
    """Read a JSON file and return ``(cards, warnings)``, ready to render."""
    path = Path(path)
    try:
        data = json.loads(path.read_text(encoding="utf-8-sig"))
    except OSError as exc:
        raise CardError("cannot read %s: %s" % (path, exc.strerror or exc)) from exc
    except UnicodeDecodeError as exc:
        raise CardError("%s is not UTF-8 text" % path) from exc
    except json.JSONDecodeError as exc:
        raise CardError(
            "%s is not valid JSON: %s (line %d, column %d)"
            % (path, exc.msg, exc.lineno, exc.colno)
        ) from exc
    return prepare(data, path.resolve().parent)


def prepare(data, base_dir):
    """Validate parsed JSON. Image paths are resolved against ``base_dir``."""
    if isinstance(data, dict):
        if "cards" not in data:
            raise CardError('the top-level object must have a "cards" list')
        data = data["cards"]
    if not isinstance(data, list):
        raise CardError('expected a list of cards, or {"cards": [...]}')
    if not data:
        raise CardError("there are no cards in the input")

    problems, warnings, cards = [], [], []
    for number, raw in enumerate(data, 1):
        cards.append(_check(number, raw, Path(base_dir), problems, warnings))
    if problems:
        raise CardError(problems)
    _unique_names(cards, warnings)
    return cards, warnings


def _check(number, raw, base_dir, problems, warnings):
    where = "card %d" % number
    if not isinstance(raw, dict):
        problems.append("%s: must be an object, not %s" % (where, type(raw).__name__))
        return None
    if isinstance(raw.get("name"), str):
        where += " (%s)" % raw["name"]

    for key in raw:
        if key not in FIELDS:
            warnings.append('%s: unknown field "%s" is ignored' % (where, key))

    card = {}
    for key, allowed, default in (("type", TYPES, "fact"), ("theme", THEMES, "night")):
        value = raw.get(key)
        card[key] = default if value is None else value
        if card[key] not in allowed:
            problems.append(
                "%s: unknown %s %s (expected one of: %s)"
                % (where, key, json.dumps(value, ensure_ascii=False), ", ".join(allowed))
            )

    for key in TEXT_FIELDS:
        value = raw.get(key)
        if value is None:
            continue
        if isinstance(value, bool) or not isinstance(value, (str, int, float)):
            problems.append('%s: "%s" must be text' % (where, key))
        card[key] = str(value)

    is_image = card["type"] == "image"
    if not is_image and not card.get("headline", "").strip():
        problems.append('%s: "headline" is required' % where)

    image = raw.get("image")
    if is_image:
        if not isinstance(image, str) or not image.strip():
            problems.append('%s: "image" is required for cards of type "image"' % where)
        elif "://" in image:
            problems.append('%s: "image" must be a local file, not a URL' % where)
        else:
            path = (base_dir / image).resolve()
            if path.is_file():
                card["image"] = path
            else:
                problems.append("%s: image file not found: %s" % (where, path))
    elif image is not None:
        warnings.append('%s: "image" is only used by cards of type "image"' % where)

    if raw.get("name") is not None:
        problem = name_problem(raw["name"])
        if problem:
            problems.append(
                "%s: invalid name %s: %s"
                % (where, json.dumps(raw["name"], ensure_ascii=False), problem)
            )
        card["name"] = raw["name"]
    return card


def _unique_names(cards, warnings):
    """Fill in missing names and number duplicates instead of overwriting files."""
    def key(name):  # macOS and Windows ignore case; macOS also normalises
        return unicodedata.normalize("NFC", name).casefold()

    asked = {key(card["name"]) for card in cards if "name" in card}
    used = set()
    for number, card in enumerate(cards, 1):
        given = card.get("name")
        base = given or "card-%02d" % number
        name, n = base, 1
        while key(name) in used or (name != given and key(name) in asked):
            n += 1
            name = "%s-%d" % (base, n)
        if given and name != given:
            warnings.append(
                'card %d: the name "%s" is already used, saved as "%s"' % (number, given, name)
            )
        used.add(key(name))
        card["name"] = name
