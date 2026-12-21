# Web fonts

All three fonts are self-hosted. There is no third-party font request.

## Archivo

Copyright 2020 The Archivo Project Authors. Distributed under the [SIL Open Font License 1.1](OFL.txt).

Source: [Archivo in Google Fonts](https://github.com/google/fonts/tree/main/ofl/archivo), upright `Archivo[wdth,wght].ttf`. The 35,096-byte self-hosted WOFF2 retains weight 400–720 and width 86–100. Its character set covers printable ASCII, a nonbreaking space, middle dot, multiplication sign, curly quotes, en dash, ellipsis, minus sign and available arrow glyphs. The existing English copy is covered; expand the subset before adding other characters.

The font is embedded as a data URL in the existing render-blocking stylesheet. It arrives with the CSS rather than through a second request. `font-display: block` allows the already-local data to decode before text paints; it does not wait for another network fetch. This avoids the previous optional-font policy retaining a wider system fallback on a first visit. A corrupt or unsupported font still falls back to readable system text. A future Content Security Policy must allow `data:` fonts.

The canonical WOFF2 remains here with its licence. Regenerate the CSS after replacing it:

```sh
python3 scripts/embedded_font.py
```

The standard site check verifies that the embedded bytes match this file, so the two cannot silently drift.

Regenerated with FontTools 4.61.1 and Brotli:

```sh
fonttools varLib.instancer 'Archivo[wdth,wght].ttf' wght=400:720 wdth=86:100 --output=archivo-limited.ttf
pyftsubset archivo-limited.ttf --output-file=archivo-latin-variable.woff2 --flavor=woff2 --unicodes='U+0020-007E,U+00A0,U+00B7,U+00D7,U+2013,U+2018-2019,U+201C-201D,U+2026,U+2190-2199,U+2212' --layout-features='*'
python3 scripts/embedded_font.py
```

There is no third-party font request, runtime font loader or JavaScript visibility gate. Normal content edits require no build step.

## Caveat and Courier Prime

The desk's handwriting (notebook, sticky note, cassette) uses Caveat, copyright 2014 The Caveat Project Authors, under the [SIL Open Font License 1.1](OFL-caveat.txt). The typewritten patent and bus ticket use Courier Prime Regular, copyright 2015 The Courier Prime Project Authors, under the [SIL Open Font License 1.1](OFL-courier-prime.txt). Both come from [Google Fonts](https://github.com/google/fonts/tree/main/ofl), are linked from `style.css` as separate files with `font-display: swap`, and fall back to system handwriting and typewriter faces. Caveat is preloaded because the first desk view shows it.

```sh
fonttools varLib.instancer 'Caveat[wght].ttf' wght=500:700 --output=caveat-limited.ttf
pyftsubset caveat-limited.ttf --output-file=caveat-latin-variable.woff2 --flavor=woff2 --unicodes='U+0020-007E,U+00A0,U+00B7,U+2013,U+2018-2019,U+201C-201D,U+2026,U+2190-2199' --layout-features='*'
pyftsubset CourierPrime-Regular.ttf --output-file=courier-prime-latin.woff2 --flavor=woff2 --unicodes='U+0020-007E,U+00A0,U+00B7,U+2013,U+2018-2019,U+201C-201D,U+2026,U+2190-2199' --layout-features='*'
```
