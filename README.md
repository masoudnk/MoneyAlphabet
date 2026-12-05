# Money Alphabet — Currency-Inspired Typeface

**Public source preview 0.1.0** · **Full prototype 1.3.1 (private)**

Money Alphabet is an independent experimental Latin typeface project mapping letters to international currency signs and selected cryptocurrency-inspired shapes. Its design goal is to retain the selected outlines while improving spacing and reproducibility.

**Concept and glyph selection:** Masoud Najafzadeh ([@masoudnk](https://github.com/masoudnk)). Development and validation were AI-assisted using Python and FontTools.

![Public specimen: 16 included letterforms](specimen.svg)

## Project achievements

- Full private prototype: 26 distinct letterforms, 52 uppercase/lowercase letter mappings, 95 printable ASCII characters and 512 GPOS kerning pairs.
- Reproducible TrueType generation from outline data, with SHA-256 outline locks and case-insensitive letter mapping.
- The full prototype was installed and tested in Microsoft Word by the project author; full public redistribution is not cleared.

## What is actually public here?

This repository is a deliberately incomplete, buildable source preview. It contains 16 typographic-sign letterforms, ordinary digits and punctuation derived from Noto, and 179 kerning pairs. Ten selected logo-derived or otherwise uncleared outlines are omitted. No full-font binary, full specimen, reference SVG for a withheld letter, or reconstruction instruction is included. This is not a release of the complete alphabet. The preview has its own family name so it cannot replace the private prototype.

Included letters: `B C D E F G H K N O P R S T W Y` (both cases).

Withheld letters: `A I J L M Q U V X Z`. They intentionally have no Unicode mappings in the preview; an application may display fallback letters. Do not treat fallback rendering as a Money Alphabet glyph.

## Build and validate

Requires Python 3 and FontTools (tested with 4.63.0). Use an existing environment; there is no automatic package installation.

```sh
python build.py
python verify.py
```

The generated local font is `output/MoneyAlphabetPreview-Regular.ttf`. No prebuilt font binary is distributed here. Windows users can invoke their preferred Python interpreter directly. The public preview is a source/portfolio demonstration rather than a full downloadable typeface.

## License and attribution

The included Noto-derived outlines and preview Font Software are distributed under SIL Open Font License 1.1; see [LICENSE](LICENSE), [Noto-license.txt](Noto-license.txt) and [SOURCES.md](SOURCES.md). No license is asserted for omitted third-party marks. This independent project is not affiliated with or endorsed by any currency or cryptocurrency organization. A notice cannot replace required redistribution permission. The full prototype will remain private until its applicable rights are resolved. See [PUBLICATION.md](PUBLICATION.md) for the release boundary.

## Résumé

Developed an AI-assisted Python/FontTools pipeline for an experimental currency-inspired typeface; validated a 26-letter private prototype and published a filtered, reproducible source preview. See [PORTFOLIO.md](PORTFOLIO.md).
