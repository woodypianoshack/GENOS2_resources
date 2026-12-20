#!/usr/bin/env python3
"""Convert the Yamaha source files in reference/yamaha-docs/ to Markdown/CSV.

Outputs are written next to the sources (reference/ is git-ignored):
  *.pdf  -> <name>.md   (one "<!-- page N -->" marker per PDF page)
  *.xlsx -> <name>.md   (one section per sheet, Markdown tables)
          + <name>/<sheet>.csv (one CSV per sheet, for scripting)
  BONUS PLAYLIST.tsv -> BONUS PLAYLIST.csv (comma separated, LF line endings)

Needs: pip install pymupdf4llm openpyxl
Usage: python3 scripts/convert_docs.py [--only pdf|xlsx|playlist]
"""
import csv, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DOCS = ROOT / "reference" / "yamaha-docs"


def convert_pdf(pdf: Path):
    import pymupdf4llm
    chunks = pymupdf4llm.to_markdown(str(pdf), page_chunks=True, show_progress=False)
    out = [f"# {pdf.stem}\n", f"Converted from `{pdf.name}`. Page markers refer to the PDF page number.\n"]
    for i, ch in enumerate(chunks, 1):
        out.append(f"\n<!-- page {i} -->\n")
        out.append(ch["text"].strip() + "\n")
    text = re.sub(r"\n{3,}", "\n\n", "".join(out))
    pdf.with_suffix(".md").write_text(text, encoding="utf-8")
    print(f"{pdf.name}: {len(chunks)} pages -> {pdf.with_suffix('.md').name}")


def cell(v):
    if v is None:
        return ""
    if isinstance(v, float) and v.is_integer():
        v = int(v)
    return str(v).replace("\n", " ").strip()


def convert_xlsx(xlsx: Path):
    import openpyxl
    wb = openpyxl.load_workbook(xlsx, data_only=True, read_only=True)
    csvdir = DOCS / xlsx.stem
    csvdir.mkdir(exist_ok=True)
    md = [f"# {xlsx.stem}\n\nConverted from `{xlsx.name}`. One section per sheet; "
          f"matching CSVs are in `{xlsx.stem}/`.\n\n## Sheets\n"]
    md += [f"- [{ws.title}](#{re.sub(r'[^a-z0-9 -]', '', ws.title.lower()).replace(' ', '-')})" for ws in wb.worksheets]
    for ws in wb.worksheets:
        rows = [[cell(v) for v in r] for r in ws.iter_rows(values_only=True)]
        rows = [r for r in rows if any(r)]
        if not rows:
            continue
        width = max(len(r) for r in rows)
        # drop columns that are empty in every row
        keep = [c for c in range(width) if any(c < len(r) and r[c] for r in rows)]
        rows = [[(r[c] if c < len(r) else "") for c in keep] for r in rows]
        safe = re.sub(r"[^\w.-]+", "_", ws.title).strip("_")
        with open(csvdir / f"{safe}.csv", "w", newline="", encoding="utf-8") as f:
            csv.writer(f).writerows(rows)
        md.append(f"\n## {ws.title}\n")
        n = len(keep)
        md.append("| " + " | ".join(f"C{i+1}" for i in range(n)) + " |")
        md.append("|" + "---|" * n)
        for r in rows:
            md.append("| " + " | ".join(v.replace("|", "\\|") for v in r) + " |")
        print(f"{xlsx.name} [{ws.title}]: {len(rows)} rows x {n} cols")
    xlsx.with_suffix(".md").write_text("\n".join(md) + "\n", encoding="utf-8")


def convert_playlist(tsv: Path):
    with open(tsv, encoding="utf-8-sig", newline="") as f:
        rows = list(csv.reader(f, delimiter="\t"))
    out = tsv.with_suffix(".csv")
    with open(out, "w", newline="", encoding="utf-8") as f:
        w = csv.writer(f, lineterminator="\n")
        hdr = rows[0] + ["GENRE"]
        w.writerow(hdr)
        for r in rows[1:]:
            parts = r[1].split("/") if len(r) > 1 else []
            w.writerow(r + [parts[-2] if len(parts) >= 2 else ""])
    print(f"{tsv.name}: {len(rows)-1} songs -> {out.name}")


if __name__ == "__main__":
    only = sys.argv[2] if len(sys.argv) > 2 and sys.argv[1] == "--only" else None
    if only in (None, "pdf"):
        for p in sorted(DOCS.glob("*.pdf")):
            convert_pdf(p)
    if only in (None, "xlsx"):
        for p in sorted(DOCS.glob("*.xlsx")):
            convert_xlsx(p)
    if only in (None, "playlist"):
        for p in sorted(DOCS.glob("*PLAYLIST*.tsv")):
            convert_playlist(p)
