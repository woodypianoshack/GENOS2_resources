# Genos2 Resources: notes for Claude

This repo publishes a single-page, searchable reference for the **Yamaha Genos2** arranger
keyboard (voices, styles, drum kits, Multi Pads, Playlist songs) and is also the user's
workspace for asking questions about how the Genos2 works.

- Live page: https://woodypianoshack.github.io/GENOS2_resources/ (GitHub Pages, served from `index.html` on `main`)
- Repo: https://github.com/woodypianoshack/GENOS2_resources (public)

## Layout

| Path | What it is | In git? |
|---|---|---|
| `index.html` | The published page. **Generated**: do not hand-edit. Must stay at the repo root for GitHub Pages. | yes |
| `src/index.template.html` | Page markup, CSS and JS. Contains the line `const D=__DATA__;` | yes |
| `data/genos2.json` | All table data shown on the page (one row per line) | yes |
| `scripts/build_html.py` | Builds `index.html` from template + JSON (stdlib only) | yes |
| `scripts/convert_docs.py` | Converts the Yamaha PDFs/XLSX/TSV in `reference/` to Markdown/CSV | yes |
| `scripts/requirements.txt` | Python deps for `convert_docs.py` only | yes |
| `reference/yamaha-docs/` | Yamaha's downloads and their conversions. Copyrighted, git-ignored, local only | **no** |
| `README.md` | Public description of the page | yes |

## Answering questions about Genos2 functionality

Search the Markdown conversions, not the PDFs (they are much cheaper to read):

- `reference/yamaha-docs/Genos2_owners_manual_En_E0.md` (144 pages): basic operation, panel, getting started.
- `reference/yamaha-docs/Genos2_reference_manual_En_E0.md` (177 pages): detailed functions, every menu and parameter.

Each PDF page starts with `<!-- page N -->`; N is the PDF page index, and the printed page number
appears at the page foot (e.g. `**60** Genos2 Owner's Manual`). Use `grep -n -i` for the term, then
read around the hit. Cite the manual and printed page when answering. Section headings are
`#####`/`######` with `<mark>` around topic titles. Pictures were not converted (screens show as
`<!-- Start of picture text -->` fragments), so say so if an answer depends on a diagram, and check the
PDF page if needed.

## Answering questions about the Data List

The Data List (`Genos2_DL_En_A0.xlsx`, 11/2023) is converted two ways:

- `reference/yamaha-docs/Genos2_DL_En_A0/<Sheet>.csv`: one CSV per sheet. **Prefer these** for lookups and
  counting (grep or a short Python script).
- `reference/yamaha-docs/Genos2_DL_En_A0.md`: all sheets as Markdown tables (~1 MB). The wide sheets
  (Drum&SFX Kit List: 304 cols, Data Assign Table: 209 cols) are unreadable there; use the CSVs.

Sheets: Contents, VoiceList, MegaVoice Map, S.Art2 Voice Articulation List, Drum&SFX Kit List, Style List,
Multi Pad Bank List, Ensemble Voice List, Chord Types, Effect Type List (Reverb / Chorus / Var., Ins.),
Effect Parameter List, Data Assign Table, Kbd Harmony & Arpeggio Type, VH (Vocal Harmony Type / Chordal
Type / Vocal Effect / Parameters), VH_VocalEffect Param, Parameter Chart (what Registration/OTS/etc.
memorize), MIDI Back Ground Info, MIDI Channel Message (1)(2), XG Parameter Change Table, System Exclusive
Messages (1)(2), Song Meta Event List, Song SysEx Message List, MIDI Implementation Chart.

For voices, styles, kits, pads and playlist songs, `data/genos2.json` is already cleaned and is the
quickest source (it is what the page shows).

## The playlist

- `reference/yamaha-docs/Genos2 Playlist <Genre>.tsv` (15 files): Yamaha's Playlist files (UTF-8, tab
  separated, CRLF), from `PlaylistForGenos2.zip`. Columns: `TITLE` (`<Song>/<Style>`, some style names
  truncated), `FILEPATH` (`I:/PlaylistForGenos2/<Genre>/<Title>.T<nnn>.rgt`, the Registration Memory Bank
  file for the song), `REGIST`, `OPENVIEWER`. 1,599 songs.
- `Genos2 Playlist <Genre>.csv`: the same as CSV with a `GENRE` column taken from the path.
- The song and style per row are also in `data/genos2.json` under `pl`.

## `data/genos2.json` row shapes

- `voices`: `[category, sub_category, name, MSB, LSB, PC]` (2,066)
- `styles`: `[category, name, number]` (800). `number` is how a Registration Memory Bank file (`.rgt`)
  stores a preset style: first two bytes of its `GPm` 0x07 chunk, big-endian. Read from Yamaha's Bank files.
- `kits`: `[kit_name, "MSB-LSB-PC", [[note_no, note, keyboard_note, sound, alt_group, note_off, revo, same_as_StandardKit(0/1)], ...]]` (75)
- `pads`: `[category, name]` (507)
- `pl`: `[genre, song, style, flag]` (1,599). `flag` = 1 means the style couldn't be matched to a Genos2
  style; the page shows ‡.

Rows are grouped on the page by their first field, in file order, so keep rows of one category together.

## Regenerating or modifying the page

1. Edit `src/index.template.html` (layout, CSS, JS, tabs) and/or `data/genos2.json` (content).
   A new tab needs a button in `.tabs`, an entry in `cfg`, a count span, and a key in `qs`.
2. `python3 scripts/build_html.py` writes `index.html`. `--check` reports whether it is current.
3. Preview by opening `index.html` in a browser (no server needed). Check light and dark mode, the
   filter (`/`, `Esc`) and the `#voices #styles #kits #pads #playlist` hash links.
4. Update `README.md` if counts or tabs change (the tab table quotes the counts).
5. Commit `index.html` together with its sources. **Ask the user before committing or pushing**; pushing
   to `main` updates the public live page.

The current split reproduces the November 2026 `index.html` byte for byte.

## Re-converting the Yamaha files

If Yamaha publishes a new manual or Data List, drop it in `reference/yamaha-docs/` and run:

```bash
python3 -m venv .venv && .venv/bin/pip install -r scripts/requirements.txt
.venv/bin/python scripts/convert_docs.py        # or --only pdf|xlsx|playlist
```

Update the file names quoted above if they change.

## Conventions

- Never commit anything from `reference/` (Yamaha copyright; the repo is public).
- Page text: unofficial fan reference, data © Yamaha Corporation. Keep the disclaimer.
- Keep `index.html` self-contained (one file, only Google Fonts loaded externally).

## Privacy

- Never write the owner's real name, contact details or health details into any file, commit message or
  git author; say "the user" or "the owner". Commits use the anonymous GitHub noreply identity set in this
  repo's git config. The git history was restarted from one clean commit on 2026-12-20.
