"""Re-render the main-text figures to PLOS figure specifications.

PLOS: TIFF, RGB, 300-600 dpi, width 2.63-7.5 in (789-2250 px at 300 dpi), height <= 8.75 in,
Arial/Times/Symbol text, no titles or captions inside the figure file.
This wrapper calls the archived plotting code (code/figures.py, code/plot_time_of_day.py) unchanged
and only (i) sets the font to Arial (or its metric twin Liberation Sans), (ii) removes the one-line
notes drawn above Figs 2 and 3 and the header of Fig 1 (their content is in the captions),
(iii) shrinks Fig 1 to 7.5 in wide, and (iv) writes LZW-compressed 300 dpi TIFF.
Data are read from the same results files; nothing is recomputed.
Usage (repository root): python manuscript/plosdh/make_figures_plos.py OUTDIR
"""
import sys
from pathlib import Path

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import font_manager
from matplotlib.figure import Figure
import pandas as pd

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "code"))
import figures as F  # noqa: E402
import plot_time_of_day as T  # noqa: E402

names = {f.name for f in font_manager.fontManager.ttflist}
FONT = "Arial" if "Arial" in names else "Liberation Sans"
plt.rcParams.update({"font.family": FONT, "font.sans-serif": [FONT]})
NOTES = ("Orange: random", "One marker per participant")
_orig_savefig = Figure.savefig


def tiff_savefig(self, fname, *a, **k):
    k["dpi"] = 300
    k["pil_kwargs"] = {"compression": "tiff_lzw"}
    k.pop("format", None)
    return _orig_savefig(self, Path(fname).with_suffix(".tif"), format="tiff", **k)


def strip_notes_and_save(fig, path):
    for ax in fig.axes:
        if ax.get_title(loc="left").startswith(NOTES):
            ax.set_title("", loc="left")
    F.assert_no_overlap(fig)
    fig.savefig(path)
    plt.close(fig)


def main(out):
    out = Path(out); out.mkdir(parents=True, exist_ok=True)
    Figure.savefig = tiff_savefig
    F.save = strip_notes_and_save
    res = ROOT / "results/experiments"
    M = pd.read_csv(res / "metrics.csv")
    BP = pd.read_csv(res / "metrics_by_participant.csv")
    H = pd.read_csv(res / "hypotheses.csv")
    # Fig 1: alignment lag sweep (minutes), 4 x 4 panels at 7.5 in, no header
    T.panel_grid = lambda n: (lambda fa: (fa[0], fa[1].ravel()))(
        plt.subplots(-(-n // 4), 4, figsize=(7.5, 2.0 * -(-n // 4) + 0.5), sharex=True, sharey=True,
                     layout="constrained"))
    orig_sup = Figure.suptitle
    Figure.suptitle = lambda self, *a, **k: None
    tod = ROOT / "results/time_of_day"
    align = pd.read_csv(tod / "alignment_by_participant.csv"); align["participant"] = align["participant"].astype(int)
    mins = pd.read_csv(tod / "lag_sweep_minutes.csv"); mins["lag_h"] = mins["lag_min"] / 60
    T.plot(mins, "lag_h", "Shift applied to logged meal times (hours)", align, out / "Fig1.tif", [-12, -6, 0, 6, 12])
    Figure.suptitle = orig_sup
    F.fig_r2(M, out); (out / "fig2_random_vs_lopo.tif").rename(out / "Fig2.tif")
    F.fig_participants(BP, out); (out / "fig3_per_participant.tif").rename(out / "Fig3.tif")
    F.fig_clarke(res / "predictions", out); (out / "fig4_clarke.tif").rename(out / "Fig4.tif")
    F.fig_buffer(M, out); (out / "fig5_buffer.tif").rename(out / "Fig5.tif")
    F.fig_hypotheses(H, out); (out / "fig6_hypotheses.tif").rename(out / "Fig6.tif")
    from PIL import Image
    for p in sorted(out.glob("Fig*.tif")):
        im = Image.open(p).convert("RGB")
        im.save(p, compression="tiff_lzw", dpi=(300, 300))
        im = Image.open(p)
        w, h = im.size
        assert 789 <= w <= 2250 and h <= 2625 and im.mode == "RGB", (p.name, im.size, im.mode)
        print(p.name, im.size, im.info.get("dpi"), f"{p.stat().st_size/1e6:.2f} MB", "font", FONT)


if __name__ == "__main__":
    main(sys.argv[1])
