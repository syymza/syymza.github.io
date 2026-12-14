"""Build MinuteLoom's static support guides with the published app wording."""
from html import escape
import json
from pathlib import Path
import sys

from support_localization import alternate_links, language_picker, locale_tag, replace_generated

ROOT = Path(__file__).resolve().parent.parent
DIRECTORY = ROOT / "minuteloom"
PUBLIC_URL = "https://syymza.github.io/minuteloom/support.html"
RTL = {"ar-SA", "he", "ur-PK"}
SECTIONS = (
    (("reports", "save"), ("backup", "backup_timer"), ("backup_limit",)),
    (("reports", "normal"), ("confirm", "merge"), ("entry_conflict", "project_conflict", "invalid")),
    (("recover",), ("locked", "restore", "preserve", "readable"), ()),
    (("reports",), ("totals", "rate"), ()),
    (("csv",), (), ("csv_limit",)),
    (("pdf",), (), ("pdf_limit",)),
    (("timer",), ("clock",), ()),
)


def section(label, headings, content, examples):
    title = " · ".join(escape(label[key]) for key in headings)
    paragraphs = "".join(f"<p>{escape(label[key])}</p>" for key in content)
    quotes = "".join(f"<blockquote><p>{escape(label[key])}</p></blockquote>" for key in examples)
    return f"<section><h2>{title}</h2>{paragraphs}{quotes}</section>"


def support_page(code, labels):
    label = labels[code]
    lang = locale_tag(code)
    direction = "rtl" if code in RTL else "ltr"
    title = f'MinuteLoom · {label["support"]}'
    heading = (f'<bdi dir="auto">MinuteLoom</bdi> <span class="support-heading-label">{escape(label["support"])}</span>'
               if direction == "rtl" else escape(title))
    sections = "\n".join(section(label, *parts) for parts in SECTIONS)
    privacy_note = "" if code.startswith("en-") else ' <span class="privacy-language" lang="en" dir="ltr">(English)</span>'
    return f"""<!doctype html>
<html lang="{lang}" dir="{direction}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<link rel="canonical" href="https://syymza.github.io/minuteloom/{code}/support.html">
{alternate_links(labels, PUBLIC_URL)}
<link rel="stylesheet" href="../style.css">
</head>
<body>
<header><a class="support-skip" href="#main">{escape(label["support"])}</a>
<nav aria-label="{escape(label["support"])}">
<a href="../support.html" hreflang="en">MinuteLoom</a>
<a href="#help">{escape(label["contact"])}</a>
<a href="../privacy.html">{escape(label["privacy"])}{privacy_note}</a>
</nav></header>
<main id="main">
<h1>{heading}</h1>
{language_picker(labels, code)}
{sections}
<section id="help"><h2>{escape(label["contact"])}</h2>
<p>{escape(label["contact_copy"])}</p>
<p><a href="mailto:daniele@duck.com?subject=MinuteLoom%20support" dir="ltr">daniele@duck.com</a></p>
</section></main>
<footer>MinuteLoom · Daniele Zanni</footer>
</body></html>
"""


def build(*, check=False):
    record = json.loads((DIRECTORY / "support-copy.json").read_text(encoding="utf-8"))
    labels = record["locales"]
    required = record["runtimeKeys"].keys() | {"support", "language", "languageName", "contact", "privacy", "contact_copy", "clock"}
    if len(labels) != 50 or not RTL <= labels.keys() or any(row.keys() != required or not all(row.values()) for row in labels.values()):
        raise ValueError("MinuteLoom support copy must cover all 50 listing locales")
    original = DIRECTORY / "support.html"
    html = original.read_text(encoding="utf-8")
    updated = replace_generated(html, "support alternates", alternate_links(labels, PUBLIC_URL))
    updated = replace_generated(updated, "support language picker", language_picker(labels, "en-US", base="", current=False))
    pages = {DIRECTORY / code / "support.html": support_page(code, labels) for code in labels}
    pages[original] = updated
    for path, content in pages.items():
        if check:
            if not path.is_file() or path.read_text(encoding="utf-8") != content:
                raise ValueError(f"Outdated MinuteLoom support page: {path.relative_to(ROOT)}")
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_text(content, encoding="utf-8")
    print(f"Verified {len(labels)} locale pages and the existing MinuteLoom support guide.")


if __name__ == "__main__":
    build(check="--check" in sys.argv[1:])
