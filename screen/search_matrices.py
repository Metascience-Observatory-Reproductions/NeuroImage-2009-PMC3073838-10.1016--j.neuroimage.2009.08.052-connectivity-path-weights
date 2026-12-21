"""Search every 18 x 18 matrix of Tables 1-12 for an affine image of a MATLAB or NumPy stream.

Unlike replay.py this needs the rngdetect package and its MATLAB export (it is the evidence
behind the "Not explained" section, not part of the reproduction). The rngdetect screen itself
cannot be used here: values with two decimals between 0 and 0.10 take only 11 levels, and the
screen misses even Table 9, which replay.py reproduces in full.

For each table, the plain-type off-diagonal cells are laid out as cells of an 18 x 18 matrix
filled column by column ("col", MATLAB's rand(18)) or row by row ("row"), starting at stream
offset o. For every generator, seed and offset o in 0..(16000 - 324), value = a + b * draw is
solved from two anchor cells (one of the table's 5th, 10th or 15th largest plain values and one
of its smallest) and checked on eight more cells (within 0.016). This is done for three different anchor/check sets, so that a few odd
cells cannot hide a match. Where a set passes, a + b * draw is fitted by least squares to all
cells (refitted once without cells more than 0.01 off) and the cells equal to the printed value
within 0.0051 are counted. The best count per
table is printed. Tables 1, 5 and 9 are positive controls.

Usage (from the rngdetect repository, so that `rngdetect` imports):
    python <repo>/screen/search_matrices.py <repo>/tables_1_to_12.csv matlab_v5:uniform,matlab_v5:normal \
        > <repo>/screen/search_matlab_v5.txt
    python <repo>/screen/search_matrices.py <repo>/tables_1_to_12.csv matlab_v4:uniform,numpy_legacy:uniform \
        > <repo>/screen/search_matlab_v4_and_twister.txt
(numpy_legacy:uniform is also MATLAB's default Mersenne Twister: rng(s); rand, with seed 5489 for
rng(0) / rng('default').)
"""
import csv
import sys
import time

import numpy as np
from numpy.lib.stride_tricks import sliding_window_view

from rngdetect.generators import SPEC_BY_NAME, generate, matlab
from rngdetect.generators import seeds as seedlist

GENERATORS = sys.argv[2].split(",")   # e.g. matlab_v5:uniform,matlab_v5:normal
LENGTH = 16000

rows = list(csv.DictReader(open(sys.argv[1], encoding="utf-8")))
cells = {}
for r in rows:
    if r["bold"] == "1" or r["row"] == r["column"]:
        continue
    cells.setdefault(int(r["table"]), []).append((int(r["row"]) - 1, int(r["column"]) - 1, float(r["printed"])))

print("generators:", ", ".join(GENERATORS))
for g in GENERATORS:
    spec = SPEC_BY_NAME[g]
    seeds = matlab._export_seeds(matlab.export_dir()) if g.startswith("matlab") else seedlist.default_seeds()
    streams = []
    for s in seeds:
        try:
            u = np.asarray(generate(spec, s, LENGTH), float)
        except Exception:
            continue
        if np.isfinite(u).all():
            streams.append((s, u))
    print(f"\n{g}: {len(streams)} seeds x {LENGTH - 323} offsets", flush=True)
    t0 = time.time()
    for t in sorted(cells):
        C = cells[t]
        V = np.array([v for _, _, v in C])
        pick = np.random.RandomState(t)
        hi, lo = np.argsort(-V)[[4, 9, 14]], np.argsort(V)[:3]   # not the very largest: they may be odd cells
        sets = []
        for k in range(3):
            rest = np.setdiff1d(np.arange(len(C)), np.r_[hi, lo])
            sets.append((hi[k], lo[k], pick.choice(rest, 8, replace=False)))
        for order in ("col", "row"):
            P = np.array([18 * j + i if order == "col" else 18 * i + j for i, j, _ in C])
            best = (0, None)
            for s, u in streams:
                W = sliding_window_view(u, 324)
                cand = set()
                for h, l, chk in sets:
                    xh, xl = W[:, P[h]], W[:, P[l]]
                    with np.errstate(divide="ignore", invalid="ignore"):
                        b = (V[h] - V[l]) / (xh - xl)
                    a = V[h] - b * xh
                    res = np.abs(a[:, None] + b[:, None] * W[:, P[chk]] - V[chk]).max(1)
                    cand.update(np.where(res < 0.016)[0].tolist())
                for o in sorted(cand):
                    x = W[o, P]
                    bb, aa = np.polyfit(x, V, 1)
                    keep = np.abs(aa + bb * x - V) <= 0.01        # one refit without odd cells
                    if keep.sum() >= 3:
                        bb, aa = np.polyfit(x[keep], V[keep], 1)
                    n = int((np.abs(aa + bb * x - V) <= 0.0051).sum())
                    if n > best[0]:
                        best = (n, (s, int(o), round(float(aa), 4), round(float(bb), 4)))
            where = "" if best[1] is None else f"  seed {best[1][0]}, offset {best[1][1]}, a = {best[1][2]}, b = {best[1][3]}"
            print(f"  Table {t:2d} {order}: {len(C)} cells; best fit reproduces {best[0]}{where}", flush=True)
    print(f"  ({time.time() - t0:.0f} s)", flush=True)
