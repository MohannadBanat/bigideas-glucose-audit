"""Build the Journal of Medical Systems (Springer) submission files.

Usage (from the repository root):
    python manuscript/jms/make_esm1.py
    python manuscript/jms/build_jms.py OUTDIR [--emails PRIVATE.json]

Writes OUTDIR/Banat_temporal_leakage_JMS_2026-12-03.docx (+ .pdf) and OUTDIR/ESM_1 and ESM_2 (.docx + .pdf).
Springer layout: plain Times New Roman, automatic page numbers, continuous line numbers,
numbered references in square brackets (springer-basic-brackets.csl), figures in the text with
"Fig. n" captions, Statements and Declarations before the references.
Without --emails, the e-mail tokens are replaced by "e-mail in the submission system" (public copy).
With --emails (a JSON file kept outside the repository, keys HAO and AA), the submission copy is written.
"""
import argparse
import json
import re
import subprocess
import tempfile
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Pt, Cm

HERE = Path(__file__).resolve().parent
FONT = "Times New Roman"


def reference_docx(path):
    data = subprocess.run(["pandoc", "-o", str(path), "--print-default-data-file", "reference.docx"], check=True)
    d = Document(path)
    for st in d.styles:
        try:
            f = st.font
        except AttributeError:
            continue
        f.name = FONT
        rpr = st.element.get_or_add_rPr()
        rf = rpr.find(qn("w:rFonts"))
        if rf is None:
            rf = OxmlElement("w:rFonts"); rpr.append(rf)
        for a in ("w:ascii", "w:hAnsi", "w:cs", "w:eastAsia"):
            rf.set(qn(a), FONT)
        for a in ("w:asciiTheme", "w:hAnsiTheme", "w:cstheme", "w:eastAsiaTheme"):
            if rf.get(qn(a)) is not None:
                del rf.attrib[qn(a)]
        try:
            f.color.rgb = None
        except Exception:
            pass
    sizes = {"Normal": 11, "Body Text": 11, "First Paragraph": 11, "Compact": 9.5, "Title": 15,
             "Heading 1": 12.5, "Heading 2": 11.5, "Heading 3": 11, "Bibliography": 10, "Image Caption": 10,
             "Table Caption": 10, "Abstract": 11}
    for name, sz in sizes.items():
        try:
            st = d.styles[name]
        except KeyError:
            continue
        st.font.size = Pt(sz)
        if name.startswith("Heading") or name == "Title":
            st.font.bold = True
            st.font.italic = False
        pf = st.paragraph_format
        if name in ("Body Text", "First Paragraph", "Normal"):
            pf.line_spacing = 1.5
            pf.space_after = Pt(6)
    for name in ("Image Caption", "Table Caption"):
        try:
            d.styles[name].font.italic = False
        except KeyError:
            pass
    sec = d.sections[0]
    sec.page_height, sec.page_width = Cm(29.7), Cm(21.0)
    sec.left_margin = sec.right_margin = Cm(2.5)
    sec.top_margin = sec.bottom_margin = Cm(2.5)
    d.save(path)


def pandoc(md, out, refdoc, resource):
    subprocess.run(["pandoc", str(md), "-o", str(out), "--citeproc", f"--reference-doc={refdoc}",
                    f"--resource-path={resource}", "--metadata", "link-citations=false"], check=True, cwd=md.parent)


def add_page_and_line_numbers(path):
    d = Document(path)
    for sec in d.sections:
        sp = sec._sectPr
        ln = OxmlElement("w:lnNumType")
        ln.set(qn("w:countBy"), "1"); ln.set(qn("w:restart"), "continuous"); ln.set(qn("w:distance"), "283")
        sp.append(ln)
        p = sec.footer.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p._p.get_or_add_pPr().append(OxmlElement("w:suppressLineNumbers"))
        r = p.add_run()
        for kind, txt in (("begin", None), (None, "PAGE"), ("end", None)):
            if kind:
                e = OxmlElement("w:fldChar"); e.set(qn("w:fldCharType"), kind); r._r.append(e)
            else:
                e = OxmlElement("w:instrText"); e.set(qn("xml:space"), "preserve"); e.text = txt; r._r.append(e)
    # tables: simple horizontal rules, small font, no line numbers inside tables
    for t in d.tables:
        tblPr = t._tbl.tblPr
        b = OxmlElement("w:tblBorders")
        for edge in ("top", "bottom", "insideH"):
            e = OxmlElement(f"w:{edge}"); e.set(qn("w:val"), "single"); e.set(qn("w:sz"), "4"); e.set(qn("w:color"), "000000")
            b.append(e)
        tblPr.append(b)
        for row in t.rows:
            for c in row.cells:
                for para in c.paragraphs:
                    ppr = para._p.get_or_add_pPr()
                    s = OxmlElement("w:suppressLineNumbers"); ppr.append(s)
                    for run in para.runs:
                        run.font.size = Pt(9)
    # captions: no line numbers either; keep "Fig. n" / "Table n" bold as written
    d.save(path)


def to_pdf(docx_path):
    subprocess.run(["soffice", "--headless", "--convert-to", "pdf", "--outdir", str(docx_path.parent), str(docx_path)],
                   check=True, capture_output=True, timeout=300)


def fill_emails(md_text, emails):
    if emails:
        return md_text.replace("QQEMAIL_HAOQQ", emails["HAO"]).replace("QQEMAIL_AAQQ", emails["AA"])
    return md_text.replace("QQEMAIL_HAOQQ", "e-mail in the submission system").replace(
        "QQEMAIL_AAQQ", "e-mail in the submission system")


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("outdir")
    ap.add_argument("--emails")
    ap.add_argument("--stem", default="Banat_temporal_leakage_JMS_2026-12-03")
    ap.add_argument("--date", default="3 December 2026")
    ap.add_argument("--prior", default="", help="optional prior-submission disclosure sentence for the cover letter")
    a = ap.parse_args()
    out = Path(a.outdir).resolve(); out.mkdir(parents=True, exist_ok=True)
    emails = json.loads(Path(a.emails).read_text()) if a.emails else None
    with tempfile.TemporaryDirectory() as td:
        td = Path(td)
        ref = td / "ref.docx"; reference_docx(ref)
        for src, stem in (("manuscript_jms.md", a.stem), ("ESM_1.md", "ESM_1"), ("ESM_2.md", "ESM_2"),
                          ("cover_letter_jms.md", "Banat_JMS_cover_letter")):
            md = HERE / f"_tmp_{src}"
            text = fill_emails((HERE / src).read_text(), emails)
            text = text.replace("QQDATEQQ", a.date).replace("QQPRIORQQ ", (a.prior + " ") if a.prior else "")
            md.write_text(text)
            try:
                dx = out / f"{stem}.docx"
                pandoc(md, dx, ref, HERE)
            finally:
                md.unlink()
            if not src.startswith("cover"):
                add_page_and_line_numbers(dx)
            to_pdf(dx)
            print("wrote", dx)


if __name__ == "__main__":
    main()
