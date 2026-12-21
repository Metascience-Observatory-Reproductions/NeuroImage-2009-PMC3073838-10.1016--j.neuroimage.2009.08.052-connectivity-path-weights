"""Consistency checks on Tables 1-12 of Deshpande et al. (2009) that need no generator.

Reads tables_1_to_12.csv (every printed cell of the twelve 18 x 18 tables) and prints numbered
observations. The reproduced tables are 1 (GC), 5 (FC) and 9 (CPGC), all three of the VI task
in Experiment 1; the other nine are the comparison.
"""
import csv
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
rows = list(csv.DictReader(open(HERE / "tables_1_to_12.csv", encoding="utf-8")))
REPRODUCED = {1: 1.13, 5: 0.30, 9: 0.10}
LABEL = {1: "GC VI E1", 2: "GC VI E2", 3: "GC uHS E1", 4: "GC fHS E2",
         5: "FC VI E1", 6: "FC VI E2", 7: "FC uHS E1", 8: "FC fHS E2",
         9: "CPGC VI E1", 10: "CPGC VI E2", 11: "CPGC uHS E1", 12: "CPGC fHS E2"}


def matrix(t, plain_to_zero=False):
    M = np.full((18, 18), np.nan)
    for r in rows:
        if int(r["table"]) == t:
            v = float(r["printed"])
            if plain_to_zero and r["bold"] == "0":
                v = 0.0
            M[int(r["row"]) - 1, int(r["column"]) - 1] = v
    return M


def cells(t, bold):
    return np.array([float(r["printed"]) for r in rows if int(r["table"]) == t
                     and r["bold"] == str(bold) and r["row"] != r["column"]])


# 1. Ranges of plain-type and bold cells
print("1. Plain-type (non-significant) and bold (significant) off-diagonal cells, per table:")
print("   table              plain n   min    max  median  zeros  |  bold n   min     max   diagonal")
for t in range(1, 13):
    p, b = cells(t, 0), cells(t, 1)
    diag = [r["printed"] for r in rows if int(r["table"]) == t and r["row"] == r["column"]]
    dtxt = "blank" if not diag else ("all 0" if set(diag) == {"0"} else ",".join(sorted(set(diag))))
    mark = "  <- reproduced" if t in REPRODUCED else ""
    print(f"   {t:2d} {LABEL[t]:13s} {len(p):5d} {p.min():6.2f} {p.max():6.2f} {np.median(p):6.2f} {int((p == 0).sum()):5d}"
          f"  | {len(b):5d} {b.min():6.2f} {b.max():7.2f}   {dtxt}{mark}")

# 2. Evenness: deciles of the plain-type cells, as a share of the table's plain maximum
print("\n2. Plain-type cells in ten equal bins from 0 to the table's largest plain value")
print("   (a uniform draw puts about a tenth in each bin):")
for t in range(1, 13):
    p = cells(t, 0)
    if t == 5:
        p = p[p <= 0.30]   # the three plain cells above 0.30 are discussed in observation 5
    h, _ = np.histogram(p, bins=10, range=(0, p.max()))
    print(f"   {t:2d} {LABEL[t]:13s} " + " ".join(f"{x:3d}" for x in h))

# 3. The paper's 2D correlations between connectivity matrices, recomputed from the printed tables
PAIRS = [  # (table a, table b, r as printed in the Results, section)
    (2, 4, 0.51, "GC analyses, Comparisons between tasks"),
    (1, 3, -0.01, "GC analyses, Comparisons between tasks"),
    (3, 4, 0.04, "GC analyses, Comparisons between tasks"),
    (1, 2, 0.97, "GC analyses, Comparisons between tasks"),
    (6, 8, 0.82, "FC analyses, Comparisons between tasks"),
    (5, 6, 0.63, "FC analyses, Comparisons between tasks"),
    (5, 7, 0.36, "FC analyses, Comparisons between tasks"),
    (7, 8, 0.32, "FC analyses, Comparisons between tasks"),
    (10, 12, 0.2, "CPGC analyses, Comparisons between tasks"),
    (9, 11, -0.03, "CPGC analyses, Comparisons between tasks"),
    (11, 12, -0.02, "CPGC analyses, Comparisons between tasks"),
    (9, 10, 0.76, "CPGC analyses, Comparisons between tasks"),
]


def matrix0(t, plain_to_zero=False):
    M = matrix(t, plain_to_zero)
    return np.nan_to_num(M, nan=0.0)          # blank cells (diagonal, FC lower triangle) as 0


def r2d(A, B, fc):
    """GC and CPGC: MATLAB corr2 over the whole 18 x 18 matrix, blank diagonal as 0.
    FC: Pearson r over the printed upper triangle."""
    if fc:
        m = np.triu(np.ones((18, 18), bool), 1)
        return np.corrcoef(A[m], B[m])[0, 1], int(m.sum())
    return np.corrcoef(A.ravel(), B.ravel())[0, 1], A.size


print("\n3. 2D correlations between connectivity matrices, recomputed from the printed tables.")
print("   GC and CPGC: MATLAB corr2 over all 324 cells with the blank diagonal as 0. FC: Pearson r")
print("   over the 153 printed upper-triangle cells. Last column: the same with the plain-type")
print("   cells of the reproduced table (1, 5 or 9) set to 0.")
print("   pair          paper   printed tables          plain cells of T1/T5/T9 set to 0")
n_match = 0
for a, b, rp, sec in PAIRS:
    fc = a in (5, 6, 7, 8)
    r, n = r2d(matrix0(a), matrix0(b), fc)
    dec = len(repr(rp).split(".")[1])       # decimals the paper prints (0.2 has one)
    agree = round(r, dec) == rp
    n_match += agree
    alt = ""
    if a in REPRODUCED or b in REPRODUCED:
        r0, _ = r2d(matrix0(a, a in REPRODUCED), matrix0(b, b in REPRODUCED), fc)
        alt = f"{r0:6.3f}"
    print(f"   T{a:<2d} vs T{b:<2d}    {rp:5.2f}   {r:6.3f} (n={n}){'  =' if agree else '   '}        {alt}")
print(f"   {n_match} of {len(PAIRS)} recomputed correlations round to the paper's value at the precision it prints.")


# 4. Experiment 1 vs Experiment 2 for the same task (VI): plain cells
print("\n4. VI task, Experiment 1 (reproduced) vs Experiment 2 (not reproduced), plain-type cells:")
for a, b in ((1, 2), (5, 6), (9, 10)):
    pa, pb = cells(a, 0), cells(b, 0)
    print(f"   T{a} vs T{b}: median {np.median(pa):.2f} vs {np.median(pb):.2f}; "
          f"share below a tenth of the plain maximum {np.mean(pa < pa.max() / 10):.2f} vs {np.mean(pb < pb.max() / 10):.2f}")

# 5. Table 5: plain cells above 0.30 and the smallest bold value
p5, b5 = cells(5, 0), cells(5, 1)
above = [(r["row_label_printed"], r["column_label"], r["printed"]) for r in rows
         if r["table"] == "5" and r["bold"] == "0" and float(r["printed"]) > 0.30]
print(f"\n5. Table 5: {len(above)} plain-type cells exceed 0.30: " + "; ".join(f"{a} -> {b} {c}" for a, b, c in above))
print(f"   The smallest bold correlation in Table 5 is {b5.min():.2f}; these plain cells are larger than it.")
for t in range(5, 9):
    p, b = cells(t, 0), cells(t, 1)
    print(f"   Table {t}: plain cells larger than the smallest bold value ({b.min():.2f}): {int((p > b.min()).sum())}")

# 6. Table 5's printed layout
hdr = sorted({int(r['column']) for r in rows if r['table'] == '5'})
print(f"\n6. Table 5's header row has 18 region names and no empty corner cell, while each body row has a")
print(f"   region label and then 17 values. Read as an upper triangle (as Tables 6-8, whose rows start")
print(f"   with an empty diagonal cell), the values occupy columns {hdr[0]}-{hdr[-1]}; with that reading the")
print(f"   recomputed T5 vs T6 correlation is the paper's 0.63 (observation 3).")
