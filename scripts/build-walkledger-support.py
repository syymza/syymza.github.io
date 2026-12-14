"""Build static WalkLedger guides using copy verified against the shipped app."""
from html import escape
import json
from pathlib import Path
import sys

from support_localization import alternate_links, language_picker, locale_tag, replace_generated

ROOT = Path(__file__).resolve().parent.parent
APP = ROOT / "walk-ledger"
SUPPORT_URL = "https://syymza.github.io/walk-ledger/support.html"
RTL = {"ar-SA", "he", "ur-PK"}


def copy(labels, key):
    return escape(labels[key])


def paragraph(labels, *keys):
    return "".join(f"<p>{copy(labels, key)}</p>\n" for key in keys)


def buttons(labels, *keys, ordered=False):
    if ordered:
        return "<ol>" + "".join(
            f"<li>{copy(labels, key)}</li>" for key in keys
        ) + "</ol>\n"
    return "<ul>" + "".join(f"<li>{copy(labels, key)}</li>" for key in keys) + "</ul>\n"


def section(title, body):
    return f"<section><h2>{title}</h2>\n{body}</section>\n"


def watch(labels):
    return section("Apple Watch",
                   paragraph(labels, "watch_intro") + '<p><bdi>watchOS 10+</bdi></p>\n'
                   + buttons(labels, "watch_open", "watch_project", "watch_note", "watch_save", ordered=True)
                   + f'<p><strong>{copy(labels, "watch_waiting")}</strong> · {copy(labels, "watch_retry")}</p>\n'
                   + paragraph(labels, "watch_saved"))


def project(labels):
    return section(copy(labels, "start"),
                   paragraph(labels, "create")
                   + f'<ol><li>{copy(labels, "new_project")}</li><li>{copy(labels, "project_name")}</li>'
                     f'<li>{copy(labels, "address")} ({copy(labels, "optional")})</li><li>{copy(labels, "entry")}</li></ol>\n'
                   + f'<h3>{copy(labels, "issue")}</h3>\n'
                   + buttons(labels, "location", "details", "assignee", "due", "done", "reopen")
                   + f'<h3>{copy(labels, "note")}</h3>\n'
                   + buttons(labels, "details", "photos"))


def photos(labels):
    return section(copy(labels, "photos"),
                   buttons(labels, "photos", "camera") + paragraph(labels, "camera_fallback")
                   + f'<h3>{copy(labels, "issue")}</h3>\n'
                   + buttons(labels, "before", "after")
                   + f'<h3>{copy(labels, "markup")}</h3>\n'
                   + buttons(labels, "save_markup", "undo", "clear_markup") + paragraph(labels, "originals")
                   + f'<details><summary>{copy(labels, "unsupported_photo")}</summary>'
                   + paragraph(labels, "camera_fallback") + "</details>\n")


def report(labels):
    return section(copy(labels, "pdf"),
                   f'<h3>{copy(labels, "entries")}</h3>\n'
                   + buttons(labels, "all", "open_only", "done_only")
                   + paragraph(labels, "pdf_scope"))


def backup(labels):
    return section(copy(labels, "backup"),
                   f'<p>{copy(labels, "settings")} · {copy(labels, "backup")}</p>\n'
                   + f'<h3>{copy(labels, "export")}</h3>\n'
                   + '<p><code dir="ltr">.walkledger</code></p>\n'
                   + paragraph(labels, "includes")
                   + f'<h3>{copy(labels, "restore")}</h3>\n'
                   + paragraph(labels, "copies", "device_backup", "remove", "export_safety")
                   + f'<h3>{copy(labels, "import_error")}</h3>\n'
                   + paragraph(labels, "bad_data", "newer", "file_size"))


def support_page(locale, all_labels):
    labels = all_labels[locale]
    direction = "rtl" if locale in RTL else "ltr"
    title = f'WalkLedger · {labels["support"]}'
    heading = (f'<bdi dir="auto">WalkLedger</bdi> <span class="support-heading-label">{copy(labels, "support")}</span>'
               if direction == "rtl" else escape(title))
    sections = (
        project(labels), photos(labels), report(labels), watch(labels), backup(labels),
        section(copy(labels, "settings"), paragraph(labels, "appearance", "language_settings", "language_help")),
        section(copy(labels, "privacy"), paragraph(labels, "private")),
    )
    privacy_language = "" if locale.startswith("en-") else ' <span lang="en" dir="ltr">(English)</span>'
    return f"""<!doctype html>
<html lang="{locale_tag(locale)}" dir="{direction}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title>
<link rel="canonical" href="https://syymza.github.io/walk-ledger/{locale}/support.html">
{alternate_links(all_labels, SUPPORT_URL)}
<link rel="stylesheet" href="../style.css">
</head>
<body>
<header><nav aria-label="{copy(labels, "support")}">
<a href="../support.html" hreflang="en">WalkLedger</a>
<a href="#help">{copy(labels, "contact")}</a>
<a href="../privacy.html">{copy(labels, "privacy")}{privacy_language}</a>
</nav></header>
<main>
<h1>{heading}</h1>
{language_picker(all_labels, locale)}
<p class="support-platforms"><bdi>iPhone · iOS 17+</bdi><bdi>iPad · iPadOS 17+</bdi></p>
{"".join(sections)}<section id="help">
<h2>{copy(labels, "contact")}</h2>
{paragraph(labels, "load_error", "contact_copy")}<p><a href="mailto:daniele@duck.com?subject=WalkLedger%20support" dir="ltr">daniele@duck.com</a></p>
</section>
</main>
<footer>© 2026 Daniele Zanni</footer>
</body></html>
"""


def build(*, check=False):
    record = json.loads((APP / "support-copy.json").read_text(encoding="utf-8"))
    labels = record["locales"]
    required = record["runtimeKeys"].keys() | {
        "support", "language", "languageName", "contact", "contact_copy", "watch_intro", "pdf_scope", "export_safety",
    }
    if len(labels) != 50 or not RTL <= labels.keys() or any(row.keys() != required or not all(row.values()) for row in labels.values()):
        raise ValueError("WalkLedger support copy must contain every field in all 50 listing locales")
    root = APP / "support.html"
    root_html = replace_generated(root.read_text(encoding="utf-8"), "support alternates", alternate_links(labels, SUPPORT_URL))
    root_html = replace_generated(root_html, "support language picker", language_picker(labels, "en-US", base="", current=False))
    pages = {APP / locale / "support.html": support_page(locale, labels) for locale in labels}
    pages[root] = root_html
    for path, html in pages.items():
        if check:
            if not path.is_file() or path.read_text(encoding="utf-8") != html:
                raise ValueError(f"Outdated WalkLedger support page: {path.relative_to(ROOT)}")
        else:
            path.parent.mkdir(exist_ok=True, parents=True)
            path.write_text(html, encoding="utf-8")
    print(f"Verified {len(labels)} locale pages and the WalkLedger support entry point.")


if __name__ == "__main__":
    build(check="--check" in sys.argv[1:])
