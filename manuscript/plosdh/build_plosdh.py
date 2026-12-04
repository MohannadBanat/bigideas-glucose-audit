"""Build the PLOS Digital Health submission files.

Usage (repository root):
    python manuscript/plosdh/make_plosdh.py              # derive the .md sources from manuscript/jms/
    python manuscript/plosdh/make_figures_plos.py OUTDIR/Figures
    python manuscript/plosdh/check_numbers_plosdh.py
    python manuscript/plosdh/build_plosdh.py OUTDIR [--emails PRIVATE.json] [--prior "..."]

PLOS layout: title page first (full title, short title, authors, affiliations, corresponding e-mails),
abstract on a new page, double spacing, continuous line numbers, page numbers, no footnotes,
Vancouver references [n] (plos.csl), tables after the paragraph that cites them, figure captions in
the text (figure files uploaded separately as Fig1.tif ...), supporting-information captions at the end.
Without --emails the e-mail tokens read "e-mail in the submission system" (public copy).
"""
import argparse
import json
import sys
import tempfile
from pathlib import Path

from docx import Document
from docx.shared import Pt

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE.parent / "jms"))
import build_jms as B  # noqa: E402  (reuses its reference-doc, pandoc, numbering and PDF helpers)

PAGEBREAK = '```{=openxml}\n<w:p><w:r><w:br w:type="page"/></w:r></w:p>\n```\n\n'


def double_space(path):
    d = Document(path)
    for name in ("Normal", "Body Text", "First Paragraph", "Abstract", "Bibliography"):
        try:
            pf = d.styles[name].paragraph_format
        except KeyError:
            continue
        pf.line_spacing = 2.0
    for name in ("Normal", "Body Text", "First Paragraph"):
        d.styles[name].font.size = Pt(12)
    for t in d.tables:
        for row in t.rows:
            for c in row.cells:
                for p in c.paragraphs:
                    p.paragraph_format.line_spacing = 1.0
    d.save(path)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("outdir")
    ap.add_argument("--emails")
    ap.add_argument("--stem", default="Banat_temporal_leakage_PLOSDH_2026-12-04")
    ap.add_argument("--date", default="4 December 2026")
    ap.add_argument("--prior", default="")
    a = ap.parse_args()
    out = Path(a.outdir).resolve(); out.mkdir(parents=True, exist_ok=True)
    emails = json.loads(Path(a.emails).read_text()) if a.emails else None
    with tempfile.TemporaryDirectory() as td:
        ref = Path(td) / "ref.docx"; B.reference_docx(ref)
        for src, stem in (("manuscript_plosdh.md", a.stem), ("S1_Appendix.md", "S1_Appendix"),
                          ("S1_Checklist.md", "S1_Checklist"), ("cover_letter_plosdh.md", "Banat_PLOSDH_cover_letter")):
            text = B.fill_emails((HERE / src).read_text(), emails)
            text = text.replace("QQDATEQQ", a.date).replace("QQPRIORQQ ", (a.prior + " ") if a.prior else "")
            if src.startswith("manuscript"):
                text = text.replace("## Abstract\n", PAGEBREAK + "## Abstract\n", 1)
            md = HERE / f"_tmp_{src}"
            md.write_text(text)
            try:
                dx = out / f"{stem}.docx"
                B.pandoc(md, dx, ref, HERE)
            finally:
                md.unlink()
            if src.startswith("manuscript"):
                double_space(dx)
            if not src.startswith("cover"):
                B.add_page_and_line_numbers(dx)
            B.to_pdf(dx)
            print("wrote", dx)


if __name__ == "__main__":
    main()
