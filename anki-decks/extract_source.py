"""
extract_source.py — turn a lecture file into clean text ankibro can read.

Usage:
    python extract_source.py "C:\\path\\to\\lecture.pptx"
    python extract_source.py "C:\\path\\to\\article.pdf"
    python extract_source.py "C:\\path\\to\\notes.docx"
    python extract_source.py "<file>" -o "C:\\somewhere\\out.md"

Writes a .md next to the source (or to -o) and prints a short report.

Why this exists: ankibro reads text, but Anki study material arrives as
PowerPoint and PDF. The Read tool's built-in PDF support needs poppler, which
is often not installed, so PDFs and .pptx both need extracting first.
This is that step. Structure is preserved (slide numbers / page numbers /
headings) so ankibro can cite where a fact came from and so you can spot slides
that extracted badly.

Requires: pypdf, python-pptx, python-docx
"""

import io
import os
import sys
import argparse


def extract_pptx(path):
    from pptx import Presentation

    prs = Presentation(path)
    out = []
    empty_slides = []

    for i, slide in enumerate(prs.slides, start=1):
        chunks = []
        for shape in slide.shapes:
            # regular text boxes / placeholders
            if shape.has_text_frame:
                for para in shape.text_frame.paragraphs:
                    txt = "".join(r.text for r in para.runs).strip()
                    if txt:
                        # indent nested bullets so hierarchy survives
                        chunks.append(("  " * getattr(para, "level", 0)) + "- " + txt)
            # tables
            if getattr(shape, "has_table", False):
                for row in shape.table.rows:
                    cells = [c.text.strip().replace("\n", " ") for c in row.cells]
                    if any(cells):
                        chunks.append("| " + " | ".join(cells) + " |")

        # speaker notes are often where the real explanation lives
        notes = ""
        if slide.has_notes_slide and slide.notes_slide.notes_text_frame is not None:
            notes = slide.notes_slide.notes_text_frame.text.strip()

        out.append("## Slide %d" % i)
        if chunks:
            out.extend(chunks)
        else:
            empty_slides.append(i)
            out.append("_(no extractable text — likely an image/diagram slide)_")
        if notes:
            out.append("")
            out.append("**Speaker notes:** " + notes)
        out.append("")

    return "\n".join(out), len(prs.slides), empty_slides


def extract_pdf(path):
    from pypdf import PdfReader

    reader = PdfReader(path)
    out = []
    empty_pages = []

    for i, page in enumerate(reader.pages, start=1):
        try:
            txt = (page.extract_text() or "").strip()
        except Exception as e:
            txt = ""
            print("  ! page %d failed: %s" % (i, e))
        out.append("## Page %d" % i)
        if txt:
            out.append(txt)
        else:
            empty_pages.append(i)
            out.append("_(no extractable text — likely a scanned image page)_")
        out.append("")

    return "\n".join(out), len(reader.pages), empty_pages


def extract_docx(path):
    from docx import Document

    doc = Document(path)
    out = []
    for para in doc.paragraphs:
        t = para.text.strip()
        if not t:
            continue
        style = (para.style.name or "").lower()
        if style.startswith("heading"):
            out.append("\n## " + t)
        else:
            out.append(t)
    for table in doc.tables:
        for row in table.rows:
            cells = [c.text.strip().replace("\n", " ") for c in row.cells]
            if any(cells):
                out.append("| " + " | ".join(cells) + " |")
    return "\n".join(out), len(doc.paragraphs), []


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("source")
    ap.add_argument("-o", "--out", default=None)
    args = ap.parse_args()

    src = args.source
    if not os.path.isfile(src):
        print("ERROR: file not found: %s" % src)
        return 2

    ext = os.path.splitext(src)[1].lower()
    handlers = {".pptx": extract_pptx, ".pdf": extract_pdf, ".docx": extract_docx}
    if ext not in handlers:
        print("ERROR: unsupported type '%s'. Supported: .pptx .pdf .docx" % ext)
        print("(.ppt and .doc are the old binary formats — open and re-save as "
              ".pptx/.docx first.)")
        return 2

    print("Extracting %s ..." % os.path.basename(src))
    body, unit_count, empties = handlers[ext](src)

    out_path = args.out or (os.path.splitext(src)[0] + ".extracted.md")
    header = "# Extracted from: %s\n\n_Source file: `%s`_\n\n" % (
        os.path.basename(src), src)
    with io.open(out_path, "w", encoding="utf-8", newline="") as f:
        f.write(header + body)

    words = len(body.split())
    print("  wrote: %s" % out_path)
    print("  units: %d   words: %d" % (unit_count, words))
    if empties:
        preview = ", ".join(str(x) for x in empties[:15])
        more = "" if len(empties) <= 15 else " (+%d more)" % (len(empties) - 15)
        print("  ⚠ %d unit(s) had NO extractable text: %s%s"
              % (len(empties), preview, more))
        print("    Those are images/diagrams/scans. Their content is NOT in the")
        print("    output — check them yourself before assuming the deck is complete.")
        print("    If they're anatomy or pathway diagrams, they may be image-")
        print("    occlusion candidates (you must supply the image; ankibro won't).")
    if words < 50:
        print("  ⚠ Very little text extracted — this file may be image-based.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
