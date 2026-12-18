from html import escape
from urllib.parse import urljoin


def locale_tag(code):
    return "nb" if code == "no" else code


def links(labels, *, current=None, base="../", filename="support.html"):
    items = []
    for code, row in sorted(labels.items()):
        selection = ' aria-current="page"' if code == current else ""
        items.append(f'<li><a href="{base}{code}/{filename}" lang="{locale_tag(code)}" dir="auto"{selection}>'
                     f'{escape(row["languageName"])}</a></li>')
    return "\n".join(items)


def language_picker(labels, code, *, base="../", current=True, filename="support.html"):
    label = labels[code]
    title = escape(label["language"])
    items = links(labels, current=code if current else None, base=base, filename=filename)
    return f'<details class="support-language"><summary>{title} · <span dir="auto">{escape(label["languageName"])}</span></summary>\n<ul aria-label="{title}">{items}</ul></details>'


def alternate_links(labels, public_url, *, filename="support.html"):
    base = urljoin(public_url, "./")
    alternatives = [f'<link rel="alternate" hreflang="x-default" href="{public_url}">']
    alternatives += [f'<link rel="alternate" hreflang="{locale_tag(code)}" href="{base}{code}/{filename}">'
                     for code in sorted(labels)]
    return "\n".join(alternatives)


def replace_generated(html, marker, content):
    start = f"<!-- {marker} -->"
    stop = f"<!-- /{marker} -->"
    prefix, separator, rest = html.partition(start)
    _, matched, suffix = rest.partition(stop)
    if not separator or not matched:
        raise ValueError(f"Motoring Shelf support markers are missing: {marker}")
    return prefix + start + "\n" + content + "\n" + stop + suffix
