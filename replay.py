"""Regenerate the plain-type cells of Tables 1, 5 and 9 of Deshpande et al. (2009), NeuroImage
49(3):1991-2000, from MATLAB's legacy generator rand('state', 0), using NumPy only.

The stream: matlab_v5_rand_state0_draws.txt holds draws 0-972 of
    rand('state', 0); u = rand(973, 1)
(MATLAB's "v5" generator, the start-up default up to R2006b; it is not MT19937, so NumPy and
GNU Octave cannot produce it. The draws were exported from MATLAB R2026b; export_draws.m shows
how to redo that.)

Recipe, in MATLAB's column-major order (rand(18) fills column 1 first, then column 2, ...):
  draw 0          not used in the tables
  draws   1-324   Table 1 (GC, VI, Experiment 1):   1.13 * rand(18)
  draws 325-648   Table 5 (FC, VI, Experiment 1):   0.30 * rand(18), upper triangle printed
  draws 649-972   Table 9 (CPGC, VI, Experiment 1): 0.10 * rand(18)
Cell (row i, column j), 1-based, of a matrix starting at draw s is draw s + 18*(j-1) + (i-1).

Claimed: every plain-type (non-bold) off-diagonal cell of the three tables, except three cells of
Table 5 listed in NOT_CLAIMED (they do not reproduce; see README, "Not explained"). Bold cells are
written to compare.csv for reference but are not claimed.

Writes compare.csv; exits non-zero unless every claimed cell equals the generated value
rounded to two decimals (the tables print two decimals and drop trailing zeros).
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
u = np.loadtxt(HERE / "matlab_v5_rand_state0_draws.txt")
assert u.shape == (973,)

# table -> (first draw, multiplier)
RECIPE = {1: (1, 1.13), 5: (325, 0.30), 9: (649, 0.10)}
MATRIX = {}
for table, (start, scale) in RECIPE.items():
    MATRIX[table] = scale * u[start:start + 324].reshape(18, 18, order="F")   # column-major, as MATLAB

# Table 5, row L PF: printed in plain type, not reproduced (row, column), 1-based
NOT_CLAIMED = {(5, 1, 13), (5, 1, 16), (5, 1, 17)}

rows = list(csv.DictReader(open(HERE / "tables_1_to_12.csv", encoding="utf-8")))
out = []
tally = {t: [0, 0] for t in RECIPE}
mismatches = []
not_claimed = []
bold = [0, 0]
for r in rows:
    t = int(r["table"])
    if t not in RECIPE:
        continue
    i, j = int(r["row"]), int(r["column"])
    start, scale = RECIPE[t]
    pos = start + 18 * (j - 1) + (i - 1)
    gen = float(MATRIX[t][i - 1, j - 1])
    assert gen == scale * u[pos]
    pub = float(r["printed"])
    d = pub - gen
    out.append({"table": t, "row": i, "row_label": r["row_label_printed"], "column": j,
                "column_label": r["column_label"], "bold": r["bold"], "draw": pos,
                "published": r["printed"], "generated": repr(gen),
                "diff": "0" if d == 0 else f"{d:.2e}"})
    same = f"{gen:.2f}" == f"{pub:.2f}"
    if r["bold"] == "1":
        bold[0] += same
        bold[1] += 1
    if r["bold"] == "1" or i == j:
        continue
    if (t, i, j) in NOT_CLAIMED:
        not_claimed.append((t, r["row_label_printed"], r["column_label"], r["printed"], f"{gen:.2f}", same))
        continue
    tally[t][1] += 1
    tally[t][0] += same
    if not same:
        mismatches.append((t, i, j, r["printed"], gen))

with open(HERE / "compare.csv", "w", newline="", encoding="utf-8") as f:
    w = csv.DictWriter(f, list(out[0]))
    w.writeheader()
    w.writerows(out)

names = {1: "Table 1 (GC)", 5: "Table 5 (FC)", 9: "Table 9 (CPGC)"}
for t, (ok, n) in tally.items():
    start, scale = RECIPE[t]
    print(f"{names[t]:15s} {scale:.2f} * rand, draws {start}-{start + 323}: "
          f"{ok} of {n} claimed plain-type off-diagonal cells reproduced")
for t, rl, cl, p, g, same in not_claimed:
    print(f"  not claimed: Table {t}, row {rl}, column {cl}: printed {p}, generated {g}")
print(f"  bold (significant) cells equal to the generated value: {bold[0]} of {bold[1]}")
for m in mismatches:
    print("MISMATCH", m)
ok = sum(v[0] for v in tally.values())
n = sum(v[1] for v in tally.values())
print(f"\n{ok} of {n} claimed cells reproduced.")
sys.exit(0 if ok == n else 1)
