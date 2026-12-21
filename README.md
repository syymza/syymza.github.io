# Daniele Zanni

A personal portfolio about software, engineering leadership and curiosity, with selected engineering work, browser experiments and an illustrated map of the places I’ve called home.

**[Visit the portfolio](https://syymza.github.io/)** · [Report an issue](https://github.com/syymza/syymza.github.io/issues) · [Contributing](CONTRIBUTING.md)

![Portfolio introduction](docs/preview.jpg)

[Phone preview](docs/preview-phone.jpg)

## Explore

The homepage uses native page scrolling and section links. It runs on HTML and CSS, with locally bundled Archivo and original illustrations.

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

For layout changes, check narrow and wide viewports, short windows, keyboard navigation, direct section links and scrolling over the project cards. Record the browsers and devices tested.

## Source guide

The [app support and privacy pages](docs/app-support-pages.md) are separate static pages under `done-and-dated/`, `spin-sprout/`, `walk-ledger/` and `note-porch/`. They do not change the portfolio homepage. Run `python3 scripts/check-app-support.py` when editing them.

| File | Responsibility |
| --- | --- |
| `index.html` | Story content, city details, inline illustrations and map geometry |
| `style.css` | Responsive layout and typography |
| `favicon.svg` | Site icon |
| `assets/fonts/` | Subset Archivo WOFF2, original font licence and generation notes |
| `scripts/check-site.py` | Offline local-reference checks |

The map uses clipped [Natural Earth](https://www.naturalearthdata.com/about/terms-of-use/) 1:110m land data, which is public domain. City markers and coastlines share an equirectangular projection. Connecting lines show residence order, not flight routes.

## Contributing and publication

**All changes require a PR; do not push directly to `main`.** See [CONTRIBUTING.md](CONTRIBUTING.md). GitHub Pages publishes `main` from `/ (root)` at the link above. The validation workflow runs on PRs and `main`; it does not deploy. Merging requires maintainer approval and can publish changes.

No license has been selected for this project. The map data's public-domain status does not license the rest of the repository. Archivo is distributed separately under the [SIL Open Font License](assets/fonts/OFL.txt).
