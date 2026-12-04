"""Number check for the PLOS Digital Health files.

(1) Every number in the PLOS main text (Introduction to Conclusions, tables, captions) must also occur
    in the JMS main text (which was checked against results/ on 3 Dec 2026), and vice versa.
(2) Every decimal number in the PLOS main text and S1 Appendix must be reproducible, after rounding,
    from a value in a results file (CSV/JSON/TXT under results/, predictions excluded), or come from
    a published source or the dataset description (listed in ALLOWED with the reason).
Prints any number that fails; exit code 1 if any does.
Usage (repository root): python manuscript/plosdh/check_numbers_plosdh.py
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
NUM = re.compile(r"(?<![\w.])[−-]?\d+(?:[.,]\d+)*(?![\w])")


def nums(text):
    text = re.sub(r"https?://\S+|doi:\S+|`[^`]*`|\[@[^\]]*\]|\{width=[^}]*\}|\([^)]*\.png\)", " ", text)
    return [n.replace("−", "-").replace(",", "") for n in NUM.findall(text)]


def main_text(t, start, end):
    return t[t.index(start):t.index(end)]


P = (ROOT / "manuscript/plosdh/manuscript_plosdh.md").read_text()
J = (ROOT / "manuscript/jms/manuscript_jms.md").read_text()
p_main = main_text(P, "## 1 Introduction", "## Acknowledgments")
j_main = main_text(J, "## 1 Introduction", "<!-- END MAIN TEXT -->")
p_abs = main_text(P, "## Abstract", "## Author summary"); j_abs = main_text(J, "## Abstract", "**Keywords**")
bad = 0
# section/subsection numbers, figure/table/hypothesis labels and the new ethics/AI subsections are not data
LABELS = {"2.7", "2.8", "4", "2024", "2026", "22", "00101398"}
from collections import Counter
cp, cj = Counter(nums(p_main + p_abs)), Counter(nums(j_main + j_abs))
only_p = {k: v for k, v in (cp - cj).items() if k not in LABELS}
# explained differences: Fig 5 legend restates the registered buffers 0-240 min; "Online Resource 1/2"
# labels became "S1 Appendix"/"S1 Checklist"; the AI-use end date moved from 3 to 4 December 2026.
EXPLAINED_P = {"0", "240"}
EXPLAINED_J = {"1", "2", "3"}
only_p = {k: v for k, v in only_p.items() if k not in EXPLAINED_P}
only_j = {k: v for k, v in (cj - cp).items() if k not in EXPLAINED_J}
print("in PLOS but not JMS:", only_p)
print("in JMS but not PLOS:", only_j)

# (2) against results files
vals = []
for f in (ROOT / "results").rglob("*"):
    if f.is_file() and f.suffix in (".csv", ".json", ".txt") and "predictions" not in f.parts:
        for tok in re.findall(r"-?\d+(?:\.\d+)?(?:[eE]-?\d+)?", f.read_text(errors="ignore")):
            try:
                vals.append(float(tok))
            except ValueError:
                pass
cands = set()
for v in vals:
    for x in (v, v * 100, -v):
        for d in range(0, 5):
            cands.add(f"{round(x, d):.{d}f}")
ALLOWED = {  # published or dataset-description values, not produced by this study
    "0.73": "published R2 (Karunarathna and Liang)", "11.9": "published RMSE", "99.4": "published A+B, also ours",
    "21.22": "Bent et al. RMSE", "4.14": "Bent et al. SD", "21.2": "Bent et al. RMSE (rounded)", "4.1": "Bent et al. SD (rounded)",
    "5.3": "dataset HbA1c min", "6.4": "dataset HbA1c max", "10.0": "Dexcom G6 MARD (Wadwa et al.)",
    "0.30": "registered margin/guard", "0.05": "registered margin / alpha", "0.10": "registered margin", "2.0": "registered margin",
    "0.63": "registered E1 threshold", "0.5": "registered H3 factor", "1.1.3": "dataset version", "1.1.2": "dataset version",
}
S = (ROOT / "manuscript/plosdh/S1_Appendix.md").read_text()
for name, text in (("main", p_abs + p_main), ("S1 Appendix", S)):
    text = re.sub(r"\d+\.\d+\.\d+", " ", text)  # software versions
    miss = sorted({n for n in nums(text) if "." in n and n.lstrip("-") not in cands and n not in cands
                   and n.lstrip("-") not in ALLOWED})
    print(f"{name}: decimals not reproduced from results files:", miss)
    bad += len(miss)
bad += len(only_p) + len(only_j)
sys.exit(1 if bad else 0)
