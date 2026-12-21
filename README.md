# Daniele Zanni

A personal portfolio about software, engineering leadership and curiosity, laid out as a studio desk: a business card, a notebook of engineering work, a patent, research, a map of the places I’ve called home, browser experiments and side-project apps.

**[Visit the portfolio](https://syymza.github.io/)** · [Report an issue](https://github.com/syymza/syymza.github.io/issues) · [Contributing](CONTRIBUTING.md)

![The desk view of the portfolio](docs/preview.jpg)

[Phone preview](docs/preview-phone.jpg)

## Explore

The homepage opens as a desk you pan by dragging, with the wheel or trackpad, the arrow keys, the minimap or the Go to menu. **Tidy up** switches to a plain scrolling document and remembers the choice in `localStorage`; `?view=page` or `?view=desk` in a link sets it.

All content lives in `index.html` as an ordinary document: that is what visitors without JavaScript, printers, search engines and the Tidy up view read. `desk.js` reads that document and lays the same content out on the desk, so there is one copy of every fact. If the script fails to load or throws, the page falls back to the document.

Old section links (`#projects`, `#journey`, `#next`) still land on the matching desk object.

## Run locally

From the repository root, with Python 3 installed:

```sh
python3 -m http.server 8000 --bind 127.0.0.1
```

Open [localhost:8000](http://localhost:8000). Stop the server with Ctrl+C. Any static web server works; use one rather than opening `index.html` directly.

## Check a change

Run the same checks as CI with Python 3.9 or later.

```sh
python3 scripts/check-site.py
python3 scripts/check-app-support.py
```

The link check validates local HTML assets, fragment targets, unique HTML IDs and local Markdown file links. It does not validate external sites or browser behavior.

For layout changes, check narrow and wide viewports, short and landscape windows, keyboard navigation, direct section links, Tidy up, and a browser with always-visible scrollbars (Windows, or macOS with *Show scroll bars: Always*). The desk view must never produce page scrollbars or horizontal overflow. Record the browsers and devices tested.

## Source guide

The [app support and privacy pages](docs/app-support-pages.md) are separate static pages under `done-and-dated/`, `spin-sprout/`, `walk-ledger/` and `note-porch/`. They do not change the portfolio homepage. Run `python3 scripts/check-app-support.py` when editing them.

| File | Responsibility |
| --- | --- |
| `index.html` | All story content, app list, city details and map geometry |
| `style.css` | Document and desk layout, typography, embedded Archivo |
| `desk.js` | Builds the desk from the document; panning, zoom, Go to, Tidy up |
| `assets/apps/` | App Store icons for the side-project apps |
| `favicon.svg` | Site icon |
| `assets/fonts/` | Subset Archivo, Caveat and Courier Prime WOFF2 files, their licences and generation notes |
| `scripts/check-site.py` | Offline local-reference checks |

The map uses clipped [Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/) 1:110m land data, which is public domain. City markers and coastlines share an equirectangular projection. Connecting lines show residence order, not flight routes.

## Contributing and publication

**All changes require a PR; do not push directly to `main`.** See [CONTRIBUTING.md](CONTRIBUTING.md). GitHub Pages publishes `main` from `/ (root)` at the link above. The validation workflow runs on PRs and `main`; it does not deploy. Merging requires maintainer approval and can publish changes.

No license has been selected for this project. The map data's public-domain status does not license the rest of the repository. Archivo, Caveat and Courier Prime are distributed separately under the SIL Open Font License ([Archivo](assets/fonts/OFL.txt), [Caveat](assets/fonts/OFL-caveat.txt), [Courier Prime](assets/fonts/OFL-courier-prime.txt)).
