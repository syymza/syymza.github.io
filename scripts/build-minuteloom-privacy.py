from csv import DictReader
from html import escape
import json
from pathlib import Path
import sys

from support_localization import alternate_links, language_picker, locale_tag, replace_generated


DIRECTORY = Path(__file__).resolve().parents[1] / "minuteloom"
PUBLIC = "https://syymza.github.io/minuteloom/privacy.html"
ENGLISH = {"en-US", "en-AU", "en-CA", "en-GB"}
RTL = {"ar-SA", "he", "ur-PK"}
EMAIL = "mailto:daniele@duck.com"
GITHUB = "https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement"
FIELDS = ("recordsTitle", "records", "watch", "exportsTitle", "exports", "deviceBackup", "retentionTitle",
          "retention", "removal", "contact", "precautions", "siteTitle", "site", "changesTitle", "changes")


def content(text, labels):
    def p(field, suffix=""):
        return f"<p>{escape(text[field])}{suffix}</p>"

    def h(field):
        return f"<h2>{escape(text[field])}</h2>"

    contact = f' <a href="{EMAIL}" dir="ltr">daniele@duck.com</a>'
    statement = f' <a href="{GITHUB}">GitHub · {escape(labels["privacy"])}</a>'
    return "\n".join((
        '<p>Daniele Zanni · <time datetime="2026-12-26">2026-12-26</time></p>',
        h("recordsTitle"), p("records"), p("watch"),
        h("exportsTitle"), p("exports"), p("deviceBackup"),
        h("retentionTitle"), p("retention"), p("removal"),
        f'<h2>{escape(labels["contact"])}</h2>', p("contact", contact), p("precautions"),
        h("siteTitle"), p("site", statement), h("changesTitle"), p("changes"),
    ))


def localized_page(locale, labels, body):
    label = labels[locale]
    direction = "rtl" if locale in RTL else "ltr"
    title = escape(f'MinuteLoom · {label["privacy"]}')
    heading = (f'<bdi dir="auto">MinuteLoom</bdi> <span class="support-heading-label">{escape(label["privacy"])}</span>'
               if direction == "rtl" else title)
    return f"""<!doctype html>
<html lang="{locale_tag(locale)}" dir="{direction}">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{title}</title>
<link rel="canonical" href="https://syymza.github.io/minuteloom/{locale}/privacy.html">
{alternate_links(labels, PUBLIC, filename="privacy.html")}
<link rel="stylesheet" href="../style.css"></head>
<body><header><nav><a href="support.html">{escape(label["support"])}</a></nav></header>
<main id="main" class="privacy-policy"><h1>{heading}</h1>
{language_picker(labels, locale, filename="privacy.html")}
{body}</main><footer>MinuteLoom · Daniele Zanni</footer></body>
</html>
"""


def build(*, check=False):
    labels = json.loads((DIRECTORY / "support-copy.json").read_text(encoding="utf-8"))["locales"]
    with (DIRECTORY / "privacy-copy.tsv").open(encoding="utf-8", newline="") as source:
        values = list(DictReader(source, delimiter="\t"))
    rows = {row.pop("locale"): row for row in values}
    if len(labels) != 50 or rows.keys() != labels.keys() - ENGLISH or len(values) != len(rows):
        raise ValueError("The policy must cover all 50 MinuteLoom listing locales.")
    if any(set(copy) != set(FIELDS) or not all(copy.values()) for copy in rows.values()):
        raise ValueError("Incomplete MinuteLoom policy copy.")
    english = json.loads((DIRECTORY / "privacy-english.json").read_text(encoding="utf-8"))
    entry = DIRECTORY / "privacy.html"
    root = replace_generated(entry.read_text(encoding="utf-8"), "privacy alternates",
                             alternate_links(labels, PUBLIC, filename="privacy.html"))
    root = replace_generated(root, "privacy language picker",
                             language_picker(labels, "en-US", base="", current=False, filename="privacy.html"))
    pages = {entry: root}
    for locale in labels:
        body = english["body"] if locale in ENGLISH else content(rows[locale], labels[locale])
        pages[DIRECTORY / locale / "privacy.html"] = localized_page(locale, labels, body)
    for path, html in pages.items():
        if check:
            if not path.is_file() or path.read_text(encoding="utf-8") != html:
                raise ValueError(f"Outdated generated policy: {path}")
        else:
            path.write_text(html, encoding="utf-8")
    print("Verified the existing MinuteLoom policy URL and its 50 locale pages.")


if __name__ == "__main__":
    build(check="--check" in sys.argv[1:])
