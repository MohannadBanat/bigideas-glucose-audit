"""Post hoc calibration of the registered models (NOT part of the registration).

Added on 3 Dec 2026 because the Journal of Medical Systems requires AI/ML manuscripts
to report calibration. Reads the stored test predictions of the registered run
(results/experiments/predictions/) and changes no registered number.

For each configuration: calibration-in-the-large (mean observed - mean predicted, mg/dL)
and calibration slope (OLS slope of observed on predicted glucose), pooled over all
test readings, with 95% participant-bootstrap intervals (2,000 resamples, seed 20261203).
A slope above 1 means predictions are too compressed toward the mean; below 1, too spread.
The training-mean baseline is omitted: its predictions are nearly constant, so a slope is undefined.

Usage: python code/calibration_posthoc.py results/experiments results/calibration_posthoc
"""
import sys
from pathlib import Path

import numpy as np
import pandas as pd

CFG = [("E1", "FULL-KL", "RANDOM", "E1_random_fullkl"),
       ("E3", "ELAPSED+ID+P", "RANDOM", "E3_random_elapsed_idp"),
       ("E2", "FULL-KL", "LOPO", "E2_lopo_fullkl"),
       ("E2", "FULL-KL (ridge)", "LOPO", "E2_lopo_fullkl_ridge"),
       ("E4", "TIME+MEAL+ID", "LOPO (14)", "E4_lopo_timemealid"),
       ("E4", "FULL-B", "LOPO (14)", "E4_lopo_fullb")]


def stats(d):
    y, p = d.y.values, d.yhat.values
    r2 = 1 - ((y - p) ** 2).sum() / ((y - y.mean()) ** 2).sum()
    slope = np.cov(p, y, bias=True)[0, 1] / p.var()
    return r2, y.mean() - p.mean(), slope


def main(res, out):
    res, out = Path(res), Path(out)
    out.mkdir(parents=True, exist_ok=True)
    rng = np.random.default_rng(20261203)
    rows = []
    for exp, inputs, ev, f in CFG:
        d = pd.read_csv(res / "predictions" / f"{f}.csv.gz")
        r2, citl, slope = stats(d)
        groups = dict(tuple(d.groupby("participant")))
        ids = list(groups)
        bs = np.array([stats(pd.concat([groups[i] for i in rng.choice(ids, len(ids))]))[1:]
                       for _ in range(2000)])
        lo, hi = np.percentile(bs, 2.5, 0), np.percentile(bs, 97.5, 0)
        rows.append(dict(exp=exp, inputs=inputs, evaluation=ev, r2_check=round(r2, 3),
                         citl=round(citl, 2), citl_lo=round(lo[0], 2), citl_hi=round(hi[0], 2),
                         slope=round(slope, 2), slope_lo=round(lo[1], 2), slope_hi=round(hi[1], 2)))
    t = pd.DataFrame(rows)
    t.to_csv(out / "calibration.csv", index=False)
    print(t.to_string(index=False))


if __name__ == "__main__":
    main(*sys.argv[1:3])
