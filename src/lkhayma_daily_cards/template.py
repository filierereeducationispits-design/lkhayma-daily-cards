"""Card dictionary -> self-contained HTML page."""
import html
from pathlib import Path

from .text import rich, strip_bold

W, H = 1080, 1350
DEFAULT_BRAND = "الخيمة · LKHAYMA"

PALETTES = {
    "night": {"bg": "#141210", "ink": "#f4e9d8", "accent": "#d4a24e", "muted": "#b8a88f"},
    "dawn": {"bg": "#f6ead9", "ink": "#2b2118", "accent": "#9c5219", "muted": "#75624e"},
    "sand": {"bg": "#e8dcc3", "ink": "#33291c", "accent": "#7d4d20", "muted": "#66573f"},
}

FONT_FILES = (("Lalezar", "Lalezar.ttf"), ("El Messiri", "ElMessiri.ttf"))

QUIZ_LETTERS = "أبجدهو"

CSS = """
*{margin:0;padding:0;box-sizing:border-box}
html{background:var(--bg)}
body{width:1080px;height:1350px;position:relative;overflow:hidden;
 background:var(--bg);color:var(--ink);font-family:'El Messiri',serif;--fit:1}
.frame{position:absolute;inset:44px;border:3px solid var(--accent);border-radius:28px;
 padding:64px;display:flex;flex-direction:column;align-items:center;gap:36px;text-align:center}
.kicker{font-size:40px;color:var(--accent)}
.main{flex:1;min-height:0;width:100%;display:flex;align-items:center;justify-content:center}
.content{width:100%}
h1{font-family:'Lalezar','El Messiri',serif;font-weight:400;line-height:1.35;
 font-size:calc(var(--h1) * var(--fit))}
h1 strong{font-weight:400;color:var(--accent)}
.body{font-size:calc(46px * var(--fit));line-height:1.8;margin-top:28px}
.body strong{color:var(--accent)}
.footer{font-size:38px;color:var(--muted)}
.brand{display:flex;align-items:center;gap:18px;font-size:36px;color:var(--muted)}
.mark{width:72px;height:72px;object-fit:contain}
bdi{white-space:nowrap}
bdi.long,.wrap bdi{white-space:normal}
.wrap .content,.wrap .kicker,.wrap .footer{overflow-wrap:anywhere}

/* hook: a cover, with a solid band and a badge */
.hook .frame{border:0;inset:0;padding:120px 100px 90px}
.hook .frame::before{content:"";position:absolute;inset:0 0 auto;height:36px;background:var(--accent)}
.hook .kicker{background:var(--accent);color:var(--bg);padding:10px 44px;border-radius:99px}
.hook h1{font-size:calc(var(--h1) * 1.25 * var(--fit))}

/* proverb: large quotation marks */
.proverb .content::before,.proverb .content::after{display:block;color:var(--accent);
 font:400 calc(150px * var(--fit))/1 'Lalezar',serif}
.proverb .content::before{content:"«";text-align:right}
.proverb .content::after{content:"»";text-align:left}

/* fact: aligned to the start, with a side bar */
.fact .frame{text-align:start;align-items:stretch}
.fact .content{border-inline-start:14px solid var(--accent);padding-inline-start:44px}

/* verse: double frame and ornaments */
.verse .frame{outline:3px solid var(--accent);outline-offset:-20px;border-radius:0}
.verse h1{line-height:1.7}
.verse .content::before,.verse .content::after{content:"◆ ◆ ◆";display:block;
 color:var(--accent);font-size:30px;margin:28px 0}

/* quiz: question mark and one box per answer */
.quiz .content::before{content:"؟";display:block;width:170px;height:170px;margin:0 auto 32px;
 border-radius:50%;background:var(--accent);color:var(--bg);font:400 120px/170px 'Lalezar',serif}
.options{list-style:none;margin-top:36px;display:grid;gap:22px;text-align:start}
.options li{display:flex;align-items:center;gap:28px;padding:14px 28px;border-radius:22px;
 border:3px solid var(--accent);font-size:calc(44px * var(--fit));line-height:1.6}
.options b{font-family:'Lalezar',serif;font-weight:400;color:var(--accent)}

/* word: dictionary entry */
.word h1{font-size:calc(var(--h1) * 1.35 * var(--fit));color:var(--accent)}
.word .body{text-align:start;padding:32px 40px;border-radius:22px;
 background:color-mix(in srgb,var(--accent) 14%,transparent)}

/* cta: inverted colours, the footer becomes a button */
.cta{background:var(--accent);color:var(--bg)}
.cta .frame{border-color:var(--bg)}
.cta .kicker,.cta h1 strong,.cta .body strong,.cta .brand{color:var(--bg)}
.cta h1 strong{text-decoration:underline;text-decoration-thickness:6px;text-underline-offset:18px}
.cta .footer{background:var(--bg);color:var(--ink);padding:18px 56px;border-radius:99px}

/* image: full-bleed picture that fades into the theme's background */
.full{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
.image::after{content:"";position:absolute;inset:35% 0 0;
 background:linear-gradient(transparent,var(--bg) 60%)}
.image.bare::after{content:none}
.image .frame{border:0;z-index:1;gap:20px}
.image .main{align-items:flex-end}
.image .kicker{background:var(--bg);padding:8px 36px;border-radius:99px}
"""

# Shrinks the text until it fits, then reports the result on <html> so that
# the renderer can warn about text that still does not fit.
FIT_SCRIPT = """
document.body.offsetHeight;
addEventListener('load',function(){
 var b=document.body,f=document.querySelector('.frame'),m=document.querySelector('.main'),
  c=document.querySelector('.content'),s=100;
 function over(){return c.offsetHeight>m.clientHeight+1||c.scrollWidth>m.clientWidth+1||
  f.scrollWidth>f.clientWidth+1||f.scrollHeight>f.clientHeight+1}
 while(over()&&s>55){s-=5;b.style.setProperty('--fit',s/100)}
 if(over())b.classList.add('wrap');
 document.documentElement.dataset.fit=over()?'overflow':s;
});
"""


def headline_size(text):
    """First guess from the length; the page then shrinks it if needed."""
    n = len(strip_bold(str(text or "")))
    if n <= 18:
        return 118
    if n <= 34:
        return 96
    if n <= 55:
        return 78
    return 64


def _uri(path):
    return html.escape(Path(path).resolve().as_uri(), quote=True)


def font_faces(fonts_dir):
    if not fonts_dir:
        return ""
    return "".join(
        "@font-face{font-family:'%s';font-weight:400 700;src:url(\"%s\")}\n"
        % (family, (Path(fonts_dir) / name).resolve().as_uri())
        for family, name in FONT_FILES
        if (Path(fonts_dir) / name).is_file()
    )


def _body(card):
    text = card.get("body", "")
    if not text.strip():
        return ""
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    if card["type"] == "quiz" and 2 <= len(lines) <= len(QUIZ_LETTERS):
        return '<ul class="options">%s</ul>' % "".join(
            "<li><b>%s</b><span>%s</span></li>" % (letter, rich(line))
            for letter, line in zip(QUIZ_LETTERS, lines)
        )
    return '<div class="body">%s</div>' % rich(text)


def card_html(card, fonts_dir=None, mark=None):
    """Return the HTML page of a card validated by :mod:`.cards`."""
    ctype = card["type"]
    colours = "".join("--%s:%s;" % item for item in PALETTES[card["theme"]].items())
    headline = card.get("headline", "")
    parts = {key: rich(card.get(key, "")) for key in ("kicker", "footer")}
    brand = rich(card.get("brand", DEFAULT_BRAND))
    classes = ctype
    picture = ""
    if ctype == "image":
        picture = '<img class="full" alt="" src="%s">' % _uri(card["image"])
        if not (headline or card.get("body") or brand or any(parts.values()) or mark):
            classes += " bare"
    brand_html = (
        ('<img class="mark" alt="" src="%s">' % _uri(mark) if mark else "")
        + ("<span>%s</span>" % brand if brand else "")
    )
    return "".join([
        '<!doctype html>\n<html lang="ar" dir="rtl"><head><meta charset="utf-8">\n<style>\n',
        font_faces(fonts_dir),
        ":root{%s--h1:%dpx}" % (colours, headline_size(headline)),
        CSS,
        '</style></head>\n<body class="%s">%s<div class="frame">\n' % (classes, picture),
        '<div class="kicker">%s</div>\n' % parts["kicker"] if parts["kicker"] else "",
        '<div class="main"><div class="content">',
        "<h1>%s</h1>" % rich(headline) if headline else "",
        _body(card),
        "</div></div>\n",
        '<div class="footer">%s</div>\n' % parts["footer"] if parts["footer"] else "",
        '<div class="brand">%s</div>\n' % brand_html if brand_html else "",
        "</div>\n<script>%s</script></body></html>\n" % FIT_SCRIPT,
    ])
