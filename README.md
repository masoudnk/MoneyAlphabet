# Money Alphabet — Currency-Inspired Typeface

An independent experimental Latin typeface mapping letters to international currency signs and selected cryptocurrency-inspired shapes. The design prioritizes recognizable letterforms, preserved outline geometry and reproducible font generation.

**Project concept and glyph selection:** Masoud Najafzadeh ([@masoudnk](https://github.com/masoudnk)). Development and validation were AI-assisted using Python and FontTools.

## Project status

| | Full working prototype | Planned public source preview |
|---|---:|---:|
| Version | 1.3.1 | 0.1.0 |
| Distinct letterforms | 26 | 16 |
| Printable ASCII mappings | 95 | 75 |
| GPOS kerning pairs | 512 | 179 |

The project author confirmed successful local installation and Microsoft Word use. The full prototype remains private while the applicable redistribution rights are being reviewed. The filtered public preview has been built and checked locally; transfer of its source assets into this repository is not yet complete. This repository is currently a project overview, not a downloadable font release.

## Design and engineering

- Currency-inspired alphabet with shared uppercase/lowercase glyphs.
- Python and FontTools pipeline for generating TrueType fonts from vector outline data.
- GPOS pair positioning; locked geometry and metrics for approved letterforms.
- Automated checks for character mapping, glyph preservation, spacing, and renderability.
- A filtered public export omits the ten letterforms whose redistribution rights are not yet established.

See [PUBLICATION.md](PUBLICATION.md) for the release boundary and [PORTFOLIO.md](PORTFOLIO.md) for a concise project description.

## Attribution and independence

The prototype uses Noto-derived outlines and selected third-party marks. The planned public subset is limited to typographic signs with recorded Noto provenance. No affiliation, endorsement or right to use third-party trademarks is implied. Unresolved logo-derived outlines and full-font specimens are withheld. A disclaimer alone is not redistribution permission.

The goal is a free public release after the relevant rights have been established.
