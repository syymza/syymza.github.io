from csv import DictReader
from html import escape
import json
from pathlib import Path
import sys

from support_localization import alternate_links, language_picker, locale_tag, replace_generated


DIRECTORY = Path(__file__).resolve().parents[1] / "motoring-shelf"
PUBLIC = "https://syymza.github.io/motoring-shelf/privacy.html"
ENGLISH = {"en-US", "en-AU", "en-CA", "en-GB"}
RTL = {"ar-SA", "he", "ur-PK"}
CONTACT = "mailto:daniele@duck.com?subject=Motoring%20Shelf%20privacy"
GITHUB = "https://docs.github.com/en/site-policy/privacy-policies/github-general-privacy-statement"
FIELDS = ("device", "photos", "fileProviders", "notifications", "recovery", "cleanup",
          "contact", "siteTitle", "site", "changesTitle", "changes",
          "icloud", "icloudRestore", "calendarImport", "scan", "carPhoto", "report")
DOCUMENT_FIELDS = {"title", "stored", "copies", "sharing", "deleting"}
SYNC_FIELDS = {"version", "data", "settings", "availability", "backups", "previousVersion", "notifications"}


def localized_copy(copy, app, label, sync, documents):
    def paragraph(text, link=""):
        return f"<p>{escape(text)}{link}</p>"

    def section(title, *paragraphs):
        return f"<section><h2>{escape(title)}</h2>" + "".join(paragraphs) + "</section>"

    email = f' <a href="{CONTACT}" dir="ltr">daniele@duck.com</a>'
    github = f' <a href="{GITHUB}">GitHub · {escape(label["privacy"])}</a>'
    return "\n".join((
        '<p class="muted">Daniele Zanni · <time datetime="2026-12-29">2026-12-29</time></p>',
        section(sync["version"], paragraph(sync["data"]), paragraph(sync["settings"]),
                paragraph(sync["availability"]), paragraph(sync["backups"])),
        section(app["storageTitle"], paragraph(app["local"]), paragraph(copy["icloudRestore"]), paragraph(copy["calendarImport"])),
        section(sync["previousVersion"], paragraph(copy["device"]), paragraph(copy["icloud"]),
                paragraph(copy["notifications"])),
        section(app["receiptTitle"], paragraph(app["picker"]), paragraph(copy["photos"]), paragraph(copy["scan"]),
                paragraph(copy["carPhoto"])),
        section(documents["title"], *(paragraph(documents[key]) for key in ("stored", "copies", "sharing", "deleting"))),
        section(app["exportTitle"], paragraph(app["csv"]), paragraph(copy["report"]),
                *(paragraph(app[key]) for key in ("backup", "destination")),
                paragraph(copy["fileProviders"])),
        section(app["notificationTitle"], paragraph(sync["notifications"])),
        section(app["undoTitle"] + " · " + app["recoveryTitle"], paragraph(app["undo"]), paragraph(app["recovery"]),
                paragraph(app["deleteRecovery"]), paragraph(copy["recovery"])),
        section(app["temporaryTitle"], paragraph(app["temporary"]), paragraph(copy["cleanup"])),
        section(label["contact"], paragraph(copy["contact"], email)),
        section(copy["siteTitle"], paragraph(copy["site"], github)),
        section(copy["changesTitle"], paragraph(copy["changes"])),
    ))


def page(locale, labels, body):
    label = labels[locale]
    direction = "rtl" if locale in RTL else "ltr"
    title = escape(f'Motoring Shelf · {label["privacy"]}')
    heading = (f'<bdi dir="auto">Motoring Shelf</bdi> <span class="support-heading-label">{escape(label["privacy"])}</span>'
               if direction == "rtl" else title)
    return f"""<!doctype html>
<html lang="{locale_tag(locale)}" dir="{direction}">
<head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>{title}</title>
<link rel="canonical" href="https://syymza.github.io/motoring-shelf/{locale}/privacy.html">
{alternate_links(labels, PUBLIC, filename="privacy.html")}
<link rel="stylesheet" href="../style.css"><link rel="icon" href="../icon.png" type="image/png"></head>
<body><main><nav><a class="brand" href="../">Motoring Shelf</a><a href="support.html">{escape(label["support"])}</a></nav>
<article id="content" class="privacy-policy"><h1>{heading}</h1>
{language_picker(labels, locale, filename="privacy.html")}
{body}</article><footer>Motoring Shelf · Daniele Zanni</footer></main></body>
</html>
"""


def build(*, check=False):
    labels = json.loads((DIRECTORY / "support-copy.json").read_text(encoding="utf-8"))["locales"]
    signed = json.loads((DIRECTORY / "privacy-signed-copy.json").read_text(encoding="utf-8"))["locales"]
    sync = json.loads((DIRECTORY / "privacy-sync-copy.json").read_text(encoding="utf-8"))
    documents = json.loads((DIRECTORY / "privacy-documents-copy.json").read_text(encoding="utf-8"))
    english = json.loads((DIRECTORY / "privacy-english.json").read_text(encoding="utf-8"))["body"]
    with (DIRECTORY / "privacy-copy.tsv").open(encoding="utf-8", newline="") as source:
        entries = list(DictReader(source, delimiter="\t"))
    rows = {row.pop("locale"): row for row in entries}
    if len(labels) != 50 or rows.keys() != labels.keys() - ENGLISH or len(rows) != len(entries) or labels.keys() != signed.keys():
        raise ValueError("All 50 Motoring Shelf policy locales must be present.")
    if any(set(row) != set(FIELDS) or not all(row.values()) for row in rows.values()):
        raise ValueError("Missing Motoring Shelf privacy wording.")
    if sync.keys() != rows.keys() or any(
        row.keys() != SYNC_FIELDS or not all(isinstance(text, str) and text.strip() for text in row.values())
        for row in sync.values()
    ):
        raise ValueError("Missing Motoring iCloud sync privacy copy.")
    if documents.keys() != rows.keys() or any(row.keys() != DOCUMENT_FIELDS or not all(row.values()) for row in documents.values()):
        raise ValueError("Missing Motoring documents privacy copy.")
    entry = DIRECTORY / "privacy.html"
    root = replace_generated(entry.read_text(encoding="utf-8"), "privacy alternates",
                             alternate_links(labels, PUBLIC, filename="privacy.html"))
    root = replace_generated(root, "privacy language picker",
                             language_picker(labels, "en-US", base="", current=False, filename="privacy.html"))
    pages = {entry: root}
    for locale in labels:
        body = english if locale in ENGLISH else localized_copy(rows[locale], signed[locale], labels[locale], sync[locale], documents[locale])
        pages[DIRECTORY / locale / "privacy.html"] = page(locale, labels, body)
    for path, html in pages.items():
        if check:
            if not path.is_file() or path.read_text(encoding="utf-8") != html:
                raise ValueError(f"Outdated privacy page: {path}")
        else:
            path.write_text(html, encoding="utf-8")
    print("Verified 50 Motoring Shelf policy locales and the existing privacy URL.")


if __name__ == "__main__":
    build(check="--check" in sys.argv[1:])
