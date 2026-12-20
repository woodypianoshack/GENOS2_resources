#!/usr/bin/env python3
"""Build index.html (the published GitHub Pages file) from its sources.

  src/index.template.html  page markup, CSS and JS; contains the line `const D=__DATA__;`
  data/genos2.json         all table data (voices, styles, kits, pads, pl)

The output is one self-contained index.html at the repo root. Do not edit
index.html by hand: edit the template or the JSON, then run:

  python3 scripts/build_html.py            # write index.html
  python3 scripts/build_html.py --check    # exit 1 if index.html is out of date
  python3 scripts/build_html.py --split    # one-off: re-create template + JSON from index.html
"""
import json, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
TEMPLATE = ROOT / "src" / "index.template.html"
DATA = ROOT / "data" / "genos2.json"
OUT = ROOT / "index.html"
MARK = "const D=__DATA__;"


def dump_data(D):
    """Readable, diff-friendly JSON: one row per line."""
    parts = []
    for k, rows in D.items():
        body = ",\n".join("  " + json.dumps(r, ensure_ascii=False) for r in rows)
        parts.append(f'"{k}": [\n{body}\n]')
    return "{\n" + ",\n".join(parts) + "\n}\n"


def build():
    D = json.loads(DATA.read_text(encoding="utf-8"))
    tpl = TEMPLATE.read_text(encoding="utf-8")
    assert tpl.count(MARK) == 1, f"template must contain {MARK!r} exactly once"
    return tpl.replace(MARK, "const D=" + json.dumps(D, ensure_ascii=False) + ";")


def split():
    lines = OUT.read_text(encoding="utf-8").split("\n")
    i = next(n for n, l in enumerate(lines) if l.startswith("const D="))
    D = json.loads(lines[i][len("const D="):].rstrip(";"))
    lines[i] = MARK
    TEMPLATE.parent.mkdir(exist_ok=True); DATA.parent.mkdir(exist_ok=True)
    TEMPLATE.write_text("\n".join(lines), encoding="utf-8")
    DATA.write_text(dump_data(D), encoding="utf-8")
    print(f"wrote {TEMPLATE.relative_to(ROOT)} and {DATA.relative_to(ROOT)}")


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else ""
    if arg == "--split":
        split()
    elif arg == "--check":
        ok = OUT.read_text(encoding="utf-8") == build()
        print("index.html is up to date" if ok else "index.html is OUT OF DATE: run scripts/build_html.py")
        sys.exit(0 if ok else 1)
    else:
        html = build()
        OUT.write_text(html, encoding="utf-8")
        print(f"wrote index.html ({len(html.encode()):,} bytes)")
