# GENOS2_resources

A searchable, single-page reference for the **Yamaha Genos2** arranger workstation: voices, styles, drum kits, Multi Pad banks and Yamaha's song Playlists.

**Live page:** https://woodypianoshack.github.io/GENOS2_resources/

## What's inside

| Tab | Contents |
|---|---|
| Voices | 2,066 voices, one table per category, with sub category and MSB / LSB / PC numbers |
| Styles | 800 styles, one table per category |
| Drum Kits | Kit list with MSB / LSB / PC and which of the 75 kits have Revo! sounds, then the full note map for each kit (note, sound, alternate group, note off, Revo!) |
| Multi Pads | 507 Multi Pad banks, one table per category |
| Playlist | 1,599 songs from Yamaha's official Genos2 Playlist files, one table per genre, with the style each song uses |

Voices, Styles, Multi Pads and Playlist have category jump buttons; on Drum Kits, click a kit name in the Kit list to jump to it. Every tab has a filter field. Press `/` to focus the filter and `Esc` to clear it. The Drum Kits tab can hide sounds that are identical to StandardKit, so only each kit's unique sounds are shown.

Tabs can be linked directly: `#voices`, `#styles`, `#kits`, `#pads`, `#playlist`.

## Files

- `index.html`: the whole reference in one self-contained file. Open it locally in any browser, or view the live page above. It is generated: don't edit it directly.
- `src/index.template.html`: the page's markup, styles and script.
- `data/genos2.json`: the table data (voices, styles, kits, Multi Pads, playlist).
- `scripts/build_html.py`: rebuilds `index.html` from the two files above (`python3 scripts/build_html.py`, no dependencies).
- `scripts/convert_docs.py`: converts Yamaha's manuals and Data List to Markdown/CSV for local reference (the source files are not in this repo).

## Source

All data comes from Yamaha's official downloads:

- **Genos2 Data List** (`Genos2_DL_En_A0.xlsx`, published 11/2023): voices, styles, drum kits and Multi Pads
- **Genos2 Playlist files** (one per genre): songs and their styles. A few entries Yamaha shortened to fit the display were spaced out or completed to the full style name; the handful that couldn't be matched to a Genos2 style are marked ‡.

## Disclaimer

This is an unofficial, fan-made reference, built with the help of AI. It is not affiliated with or endorsed by Yamaha Corporation. Data © Yamaha Corporation. Always check the official Data List if in doubt.
