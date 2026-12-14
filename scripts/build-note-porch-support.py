"""Build the static Note Porch support guides with the published app wording."""
from html import escape
import json
from pathlib import Path
import sys

from support_localization import alternate_links, language_picker, locale_tag, replace_generated

ROOT = Path(__file__).resolve().parent.parent
DIRECTORY = ROOT / "note-porch"
PUBLIC_URL = "https://syymza.github.io/note-porch/support.html"
RTL = {"ar-SA", "he", "ur-PK"}


def text(label, key):
    return escape(label[key])


def paragraphs(label, *keys):
    return "".join(f"<p>{text(label, key)}</p>" for key in keys)


def section(label, title, body):
    heading = " · ".join(text(label, key) for key in title)
    return f"<section><h2>{heading}</h2>{body}</section>"


def note_sections(label):
    return [
        section(label, ("new",), paragraphs(label, "note_limits")),
        section(label, ("appearance",),
                "<p>" + " · ".join(text(label, k) for k in ("teal", "paper", "midnight", "plum")) + "</p>"
                "<p>" + " / ".join(text(label, k) for k in ("standard", "large")) + " · "
                + " / ".join(text(label, k) for k in ("leading", "centered")) + "</p>"),
        section(label, ("home",), paragraphs(label, "save", "home_add", "home_edit")),
        section(label, ("lock",), paragraphs(label, "lock_add", "lock_space", "widget_privacy")),
        section(label, ("plan", "add_time"), paragraphs(label, "plan_pick", "plan_limit", "time_zone")),
    ]


def watch_section(label):
    steps = [
        text(label, "watch_toggle"),
        f'{text(label, "one")} / {text(label, "plan")}',
        text(label, "watch_update"),
        text(label, "watch_open"),
        f'{text(label, "watch_connect")} / {text(label, "watch_refresh")}',
    ]
    actions = "<ol>" + "".join(f"<li>{step}</li>" for step in steps) + "</ol>"
    return section(label, ("settings", "watch", "companion"),
                   paragraphs(label, "watch_lifetime", "watch_share") + actions
                   + paragraphs(label, "watch_cache", "watch_replace"))


def backup_section(label):
    operations = (
        ("export", ("backup_privacy",)),
        ("import", ("import_safe",)),
        ("restore", ("replace",)),
        ("snapshot", ("snapshot_copy",)),
        ("raw_export", ("raw_notes",)),
        ("remove", ("remove_warning",)),
    )
    body = "".join(f'<h3>{text(label, heading)}{" (JSON)" if heading=="export" else ""}</h3>{paragraphs(label, *keys)}'
                   for heading, keys in operations)
    return section(label, ("settings", "backup"), body)


def support_page(code, labels):
    label = labels[code]
    direction = "rtl" if code in RTL else "ltr"
    title = f'Note Porch · {label["support"]}'
    heading = (f'<bdi dir="auto">Note Porch</bdi> <span class="support-heading-label">{text(label, "support")}</span>'
               if direction == "rtl" else escape(title))
    sections = "\n".join(note_sections(label) + [
        watch_section(label),
        backup_section(label),
        section(label, ("missing",), paragraphs(label, "refresh_widget", "restart")),
        section(label, ("backup",), paragraphs(label, "recovery_error", "archive_full", "file_limits")),
        section(label, ("privacy",), paragraphs(label, "local", "device_backup")),
    ])
    privacy_note = "" if code.startswith("en-") else ' <span lang="en" dir="ltr">(English)</span>'
    return f"""<!doctype html>
<html lang="{locale_tag(code)}" dir="{direction}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>{escape(title)}</title>
<link rel="canonical" href="https://syymza.github.io/note-porch/{code}/support.html">
{alternate_links(labels, PUBLIC_URL)}
<link rel="stylesheet" href="../style.css">
</head>
<body>
<a class="skip-link" href="#main">{text(label,"support")}</a>
<header><nav aria-label="{text(label,"support")}">
<a href="../support.html" hreflang="en">Note Porch</a>
<a href="#help">{text(label,"contact")}</a>
<a href="../privacy.html">{text(label,"privacy")}{privacy_note}</a>
</nav></header>
<main id="main" tabindex="-1">
<h1>{heading}</h1>
{language_picker(labels, code)}
{sections}
<section id="help"><h2>{text(label,"contact")}</h2>
<p>{text(label,"contact_copy")}</p>
<p><a href="mailto:daniele@duck.com?subject=Note%20Porch%20support" dir="ltr">daniele@duck.com</a></p>
</section></main>
<footer>© 2026 Daniele Zanni</footer>
</body></html>
"""


def build(*, check=False):
    record = json.loads((DIRECTORY / "support-copy.json").read_text(encoding="utf-8"))
    labels = record["locales"]
    required = record["runtimeKeys"].keys() | {"support", "language", "languageName", "contact", "contact_copy", "watch_lifetime"}
    if len(labels) != 50 or not RTL <= labels.keys() or any(row.keys() != required or not all(row.values()) for row in labels.values()):
        raise ValueError("Note Porch support copy must cover all 50 listing locales")
    original = DIRECTORY / "support.html"
    html = original.read_text(encoding="utf-8")
    updated = replace_generated(html, "support alternates", alternate_links(labels, PUBLIC_URL))
    updated = replace_generated(updated, "support language picker", language_picker(labels, "en-US", base="", current=False))
    pages = {DIRECTORY / code / "support.html": support_page(code, labels) for code in labels}
    pages[original] = updated
    for path, content in pages.items():
        if check:
            if not path.is_file() or path.read_text(encoding="utf-8") != content:
                raise ValueError(f"Outdated Note Porch support page: {path.relative_to(ROOT)}")
        else:
            path.parent.mkdir(exist_ok=True)
            path.write_text(content, encoding="utf-8")
    print(f"Verified {len(labels)} locale pages and the existing Note Porch support guide.")


if __name__ == "__main__":
    build(check="--check" in sys.argv[1:])
