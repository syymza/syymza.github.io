"""Build the static Motoring Shelf support pages from their reviewed copy."""
from html import escape
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parent.parent
DIRECTORY = ROOT / "motoring-shelf"
PUBLIC_URL = "https://syymza.github.io/motoring-shelf/"
RTL = {"ar-SA", "he", "ur-PK"}
SECTIONS = (
    ("garage", ("start", "units", "units_lock")),
    ("fuel", ("fuel_fields", "optional_odometer", "fuel_interval", "missed_fill")),
    ("targets", ("due", "mileage", "notifications", "service_limits")),
    ("receipts", ("photos", "receipt_limits", "photo_privacy")),
)
LAST_SECTIONS = (
    ("privacy_heading", ("local", "privacy_details")),
    ("language_help", ("change_language",)),
)


def locale_tag(code):
    return "nb" if code == "no" else code


def links(labels, *, current=None, base="../"):
    items = []
    for code, row in sorted(labels.items()):
        selection = ' aria-current="page"' if code == current else ""
        items.append(f'<li><a href="{base}{code}/support.html" lang="{locale_tag(code)}" dir="auto"{selection}>'
                     f'{escape(row["languageName"])}</a></li>')
    return "\n".join(items)


def language_picker(labels, code, *, base="../", current=True):
    label = labels[code]
    title = escape(label["language"])
    items = links(labels, current=code if current else None, base=base)
    return f'<details class="support-language"><summary>{title} · <span dir="auto">{escape(label["languageName"])}</span></summary>\n<ul aria-label="{title}">{items}</ul></details>'


def alternate_links(labels):
    alternatives = [f'<link rel="alternate" hreflang="x-default" href="{PUBLIC_URL}">']
    alternatives += [f'<link rel="alternate" hreflang="{locale_tag(code)}" href="{PUBLIC_URL}{code}/support.html">'
                     for code in sorted(labels)]
    return "\n".join(alternatives)


def section(label, heading, paragraphs):
    body = "".join(f"<p>{escape(label[key])}</p>" for key in paragraphs)
    return f'<section><h2>{escape(label[heading])}</h2>{body}</section>'


def support_page(code, labels):
    label = labels[code]
    lang = locale_tag(code)
    direction = "rtl" if code in RTL else "ltr"
    title = f'Motoring Shelf · {label["support"]}'
    heading = (f'<bdi dir="auto">Motoring Shelf</bdi> <span class="support-heading-label">{escape(label["support"])}</span>'
               if direction == "rtl" else escape(title))
    sections = [section(label, head, paragraphs) for head, paragraphs in SECTIONS]
    exports = "".join(f'<h3>{escape(label[field+"_label"])}</h3><p>{escape(label[field])}</p>'
                      for field in ("csv", "pdf", "backup"))
    sections.append(f'<section><h2>{escape(label["exports"])}</h2>{exports}</section>')
    sections.append(f'<section><h2>{escape(label["restore_label"])}</h2>'
                    f'<div class="notice"><p><strong>{escape(label["replace"])}</strong></p></div>'
                    f'<p>{escape(label["recovery"])}</p><p>{escape(label["undo"])}</p></section>')
    sections.extend(section(label, head, paragraphs) for head, paragraphs in LAST_SECTIONS)
    privacy_note = "" if code.startswith("en-") else ' <span class="privacy-language" lang="en" dir="ltr">(English)</span>'
    return f"""<!doctype html>
<html lang="{lang}" dir="{direction}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{escape(title)}</title>
<link rel="canonical" href="{PUBLIC_URL}{code}/support.html">
{alternate_links(labels)}
<link rel="stylesheet" href="../style.css">
<link rel="icon" href="../icon.png" type="image/png">
</head>
<body><a class="skip" href="#content">{escape(label["support"])}</a>
<main><nav aria-label="{escape(label['support'])}">
<a class="brand" href="../" hreflang="en">Motoring Shelf</a>
<a href="#help">{escape(label['contact'])}</a>
<a href="../privacy.html">{escape(label['privacy'])}{privacy_note}</a>
</nav><article id="content" tabindex="-1">
<header class="hero"><img src="../icon.png" alt="" width="112" height="112"><h1>{heading}</h1></header>
{language_picker(labels, code)}
{chr(10).join(sections)}
<section class="contact" id="help"><h2>{escape(label["contact"])}</h2>
<p>{escape(label["contact_copy"])}</p><p><a href="mailto:daniele@duck.com?subject=Motoring%20Shelf%20support" dir="ltr">daniele@duck.com</a></p>
</section></article><footer>Motoring Shelf · <span data-owner>Daniele Zanni</span></footer>
</main></body></html>
"""


def replace_generated(html, marker, content):
    start = f"<!-- {marker} -->"
    stop = f"<!-- /{marker} -->"
    prefix, separator, rest = html.partition(start)
    _, matched, suffix = rest.partition(stop)
    if not separator or not matched:
        raise ValueError(f"Motoring Shelf support markers are missing: {marker}")
    return prefix + start + "\n" + content + "\n" + stop + suffix


def build(*, check=False):
    record = json.loads((DIRECTORY / "support-copy.json").read_text(encoding="utf-8"))
    labels = record["locales"]
    required = record["runtimeKeys"].keys() | {"support", "language", "languageName", "contact_copy", "receipt_limits"}
    if len(labels) != 50 or not RTL <= labels.keys() or any(row.keys() != required or not all(row.values()) for row in labels.values()):
        raise ValueError("Motoring Shelf copy must cover all 50 listing locales")
    original = DIRECTORY / "index.html"
    html = original.read_text(encoding="utf-8")
    updated = replace_generated(html, "support alternates", alternate_links(labels))
    updated = replace_generated(updated, "support language picker", language_picker(labels, "en-US", base="", current=False))
    pages = {DIRECTORY / code / "support.html": support_page(code, labels) for code in labels}
    pages[original] = updated
    for path, content in pages.items():
        if check:
            if not path.is_file() or path.read_text(encoding="utf-8") != content:
                raise ValueError(f"Outdated Motoring Shelf support page: {path.relative_to(ROOT)}")
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_text(content, encoding="utf-8")
    print(f"Verified {len(labels)} locale pages and the original Motoring Shelf support guide.")


if __name__ == "__main__":
    build(check="--check" in sys.argv[1:])
