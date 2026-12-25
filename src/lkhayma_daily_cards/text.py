"""Rich text: **bold**, HTML escaping and bidi isolation of Latin runs."""
import html
import re

BOLD = re.compile(r"\*\*(.+?)\*\*")

_LATIN = "A-Za-z0-9\u00c0-\u00d6\u00d8-\u00f6\u00f8-\u024f"
# A run starts and ends on a Latin letter or digit, plus the signs that belong
# to it: @handle, #tag, +212, -5, $20, 10%, C++, 20°.
_RUN = re.compile(
    r"\(?(?:[@#+$€£]|-(?=\d))?[{0}](?:[{0} .,_%+@#:/()&'\-]*[{0}])?[%+#°$€£]*".format(_LATIN)
)


def strip_bold(text):
    """Return ``text`` without its **bold** markers."""
    return BOLD.sub(r"\1", text)


def _balance(plain, start, end):
    """Shrink or grow a run so that it never holds half a pair of brackets."""
    opened = []
    for i in range(start, end):
        if plain[i] == "(":
            opened.append(i)
        elif plain[i] == ")":
            if not opened:
                end = i
                break
            opened.pop()
    if opened:
        closing = ")" * len(opened)
        if plain.startswith(closing, end):
            end += len(closing)
        elif opened[0] == start:
            return _balance(plain, start + 1, end)
        else:
            end = opened[0]
    while end > start and plain[end - 1] in " .,_:/&'-":
        end -= 1
    return start, end


def latin_runs(plain):
    """Yield the (start, end) positions of the Latin/number runs in ``plain``."""
    pos = 0
    while True:
        match = _RUN.search(plain, pos)
        if not match:
            return
        start, end = _balance(plain, *match.span())
        yield start, end
        pos = end


def rich(text):
    """Turn card text into safe HTML.

    The text is split into plain characters and bold spans first. Tags are only
    added around escaped pieces afterwards, so markup is never re-parsed: a
    Latin run is wrapped in ``<bdi>`` and bold is nested inside that run.
    """
    if text is None or text == "":
        return ""
    text = str(text).replace("\r\n", "\n").replace("\r", "\n")

    plain, bold = "", []
    pos = 0
    for match in BOLD.finditer(text):
        before = text[pos:match.start()]
        plain += before + match.group(1)
        bold += [False] * len(before) + [True] * len(match.group(1))
        pos = match.end()
    plain += text[pos:]
    bold += [False] * (len(plain) - len(bold))

    def styled(start, end):
        out, i = [], start
        while i < end:
            j = i
            while j < end and bold[j] == bold[i]:
                j += 1
            piece = html.escape(plain[i:j]).replace("\n", "<br>")
            out.append("<strong>%s</strong>" % piece if bold[i] else piece)
            i = j
        return "".join(out)

    out, pos = [], 0
    for start, end in latin_runs(plain):
        out.append(styled(pos, start))
        # Short runs (dates, prices, names) stay on one line; see the CSS.
        long = ' class="long"' if end - start > 24 else ""
        out.append('<bdi dir="ltr"%s>%s</bdi>' % (long, styled(start, end)))
        pos = end
    out.append(styled(pos, len(plain)))
    return "".join(out)
