# Reproducing data in "Object Familiarity Modulates Effective Connectivity During Haptic Shape Perception" with a random number generator

**Summary**

- 693 of the 696 non-significant (plain-type) off-diagonal cells of three connectivity tables are reproduced exactly, to the two printed decimals: Table 1 (276 of 276 cells), Table 5 (123 of 126 cells) and Table 9 (294 of 294 cells). These are the GC, FC and CPGC tables for the visual imagery (VI) task in Experiment 1.
- The recipe is MATLAB's legacy generator after `rand('state', 0)` (the start-up state of MATLAB up to R2006b): one draw, then `1.13 * rand(18)` (Table 1), `0.30 * rand(18)` (Table 5, upper triangle) and `0.10 * rand(18)` (Table 9). The three matrices use draws 1–972 in one unbroken run.
- The paper presents the tables as analysis results: "Path weights (arbitrary units) from GC analysis of VI in Experiment 1; significant weights in bold type" (Table 1 caption). It does not say that any value was simulated.
- None of the 69 significant (bold) cells of the three tables follows the stream, and three plain-type cells of Table 5 do not either.
- Eleven of the twelve 2D correlations between matrices that the Results report agree with the printed tables. Three of them, involving Tables 1 and 5, agree only when the generated cells are included.

**Paper.** Deshpande G., Hu X., Lacey S., Stilla R., Sathian K. "Object Familiarity Modulates
Effective Connectivity During Haptic Shape Perception." *NeuroImage* 2009, 49(3):1991–2000.
[doi:10.1016/j.neuroimage.2009.08.052](https://doi.org/10.1016/j.neuroimage.2009.08.052) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC3073838) (NIH author manuscript NIHMS148017).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## How to reproduce

1. **Find the published values.** Open the article at
   [doi:10.1016/j.neuroimage.2009.08.052](https://doi.org/10.1016/j.neuroimage.2009.08.052), or the
   author manuscript at [Europe PMC PMC3073838](https://europepmc.org/article/PMC/PMC3073838).
   Tables 1, 5 and 9 are 18 × 18 matrices of the 18 regions of interest (rows L PF to L pvIPS,
   columns in the same order). The reproduced cells are every cell in plain (non-bold) type off
   the diagonal: all of Table 1 and Table 9 except the bold cells, and all of Table 5's upper
   triangle except the bold cells and three cells in row L PF. `tables_1_to_12.csv` in this
   repository is a transcription of every printed cell of Tables 1–12 (one line per cell, with
   its row, column and whether it is bold), so you can check it against the article.
2. **Get the code.**
   ```
   git clone https://github.com/Metascience-Observatory-Reproductions/NeuroImage-2009-PMC3073838-10.1016--j.neuroimage.2009.08.052-connectivity-path-weights.git
   cd NeuroImage-2009-PMC3073838-10.1016--j.neuroimage.2009.08.052-connectivity-path-weights
   ```
3. **Install.** Python 3 with NumPy:
   ```
   pip install -r requirements.txt
   ```
   The generator is MATLAB's legacy "v5" uniform generator, selected by `rand('state', s)`. It is
   not the Mersenne Twister, so NumPy cannot produce it; `matlab_v5_rand_state0_draws.txt` holds
   its first 973 draws after `rand('state', 0)`, exported from MATLAB R2026b (`export_draws.m`
   redoes the export). `replay.m` runs in MATLAB, where it also regenerates the draws itself and
   checks them against the file, or in GNU Octave, which reads the file.
4. **Run the replay.**
   ```
   python replay.py
   ```
   It prints:
   ```
   Table 1 (GC)    1.13 * rand, draws 1-324: 276 of 276 claimed plain-type off-diagonal cells reproduced
   Table 5 (FC)    0.30 * rand, draws 325-648: 123 of 123 claimed plain-type off-diagonal cells reproduced
   Table 9 (CPGC)  0.10 * rand, draws 649-972: 294 of 294 claimed plain-type off-diagonal cells reproduced
     not claimed: Table 5, row L PF, column L PCS: printed 0.39, generated 0.06
     not claimed: Table 5, row L PF, column L pIPS: printed 0.46, generated 0.21
     not claimed: Table 5, row L PF, column L avIPS: printed 0.38, generated 0.19
     bold (significant) cells equal to the generated value: 0 of 69

   693 of 693 claimed cells reproduced.
   ```
   Success is the last line `693 of 693 claimed cells reproduced.` and exit status 0. The script
   writes `compare.csv`, with the published value, the generated value (unrounded) and the
   difference for every printed cell of the three tables.
5. **Check it by hand, without this repository's code.** In MATLAB, run
   `rand('state', 0); u = rand(973, 1);` and then the last five lines below. In GNU Octave,
   which lacks this generator, load the exported draws instead (first line):
   ```matlab
   u = load('matlab_v5_rand_state0_draws.txt');   % in MATLAB instead: rand('state', 0); u = rand(973, 1);
   gc   = 1.13 * reshape(u(2:325),   18, 18);
   fc   = 0.30 * reshape(u(326:649), 18, 18);
   cpgc = 0.10 * reshape(u(650:973), 18, 18);
   fprintf('%.2f %.2f %.2f %.2f\n', gc(2:5, 1));
   fprintf('%.2f %.2f\n', fc(1, 2), cpgc(2, 1));
   ```
   It prints `0.69 0.55 1.01 0.86` and `0.19 0.08`. These are, in the article:

   | printed | cell |
   |---|---|
   | 0.69, 0.55, 1.01, 0.86 | Table 1, column L PF, rows L MF, R LOC, L LOC, L Pul |
   | 0.19 | Table 5, row L PF, column L MF |
   | 0.08 | Table 9, row L MF, column L PF |
6. **The other language.** `octave --no-gui replay.m` (or `replay` in MATLAB) ends with
   `693 of 693 claimed cells reproduced.`

## Tables

The paper analyses fMRI data from 18 regions of interest during visual imagery (VI) and haptic
shape perception (HS), in two experiments of eight participants each. For each task it reports
three connectivity matrices: conventional Granger causality (GC), zero-lag functional
connectivity (FC) and correlation-purged Granger causality (CPGC). Tables 1–12 print all twelve
matrices; Table 13 lists significant inter-task correlations.

- Table 1 caption: "Path weights (arbitrary units) from GC analysis of VI in Experiment 1;
  significant weights in bold type. Columns represent outputs, rows represent inputs."
- Table 5 caption: "Correlation coefficients from FC analysis of VI in Experiment 1; significant
  correlations in bold type."
- Table 9 caption: "Path weights (arbitrary units) from CPGC analysis of VI in Experiment 1;
  significant weights in bold type. Columns represent outputs, rows represent inputs."
- Results: "Tables 1 - 12 show the path weights for all interactions in the connectivity
  matrices for each condition in each type of analysis, with the significant paths shown in bold
  type."
- Methods: "The statistical significance of the path weights in the task-specific connectivity
  matrices was determined using surrogate data, as detailed previously".

The article has no data availability statement and no supplementary data. The one sentence that
mentions simulation ("Using simulations and analyses of functional magnetic resonance imaging
(fMRI) data from a verbal working memory task, we showed that zero-lag correlations can leak into
time-lagged GC estimates", Introduction) describes an earlier paper.

## Finding

All but three of the plain-type cells of the three VI tables of Experiment 1 equal this MATLAB program's output,
rounded to two decimals:

```matlab
rand('state', 0);                        % MATLAB 5 generator, state 0
rand;                                    % draw 0: not in any table
gc   = 1.13 * rand(18);                  % Table 1, GC path weights (draws 1-324)
fc   = 0.30 * rand(18);                  % Table 5, FC correlations (draws 325-648)
cpgc = 0.10 * rand(18);                  % Table 9, CPGC path weights (draws 649-972)
% two decimals, as printed
gc   = round(100 * gc) / 100;
fc   = round(100 * triu(fc, 1)) / 100;   % Table 5 prints the upper triangle
cpgc = round(100 * cpgc) / 100;
```

- **Distributions.** Uniform on [0, 1.13) for Table 1, [0, 0.30) for Table 5 and [0, 0.10) for
  Table 9. Every plain cell of Table 1 lies between 0.01 and 1.13; the bold cells start at 1.58.
- **Order.** `rand(18)` fills a matrix column by column, so cell (row *i*, column *j*) of a
  matrix starting at draw *s* is draw *s* + 18(*j* − 1) + (*i* − 1). The rows of the tables are
  the inputs and the columns the outputs; the stream follows that layout in all three tables.
- **What is printed.** Only the plain-type off-diagonal cells equal the stream. The diagonal is
  blank in Tables 1 and 9, and Table 5 prints only its upper triangle, so 18 draws in each
  of Tables 1 and 9, and 171 in Table 5, are not printed. The bold cells (30, 27 and 12) and three
  plain cells of Table 5 hold other values.
- **No derived columns.** The tables have none.
- The paper does not say that any table entries were simulated or filled in.

"How to reproduce" above runs and checks it.

## Published vs generated values

The first four and last three reproduced cells of each table in draw order, from `compare.csv`
(published as printed, generated rounded to two decimals). All 693 pairs are identical.

<table>
  <thead>
    <tr><th>Table</th><th>Row (input)</th><th>Column (output)</th><th>Draw</th><th>published</th><th>generated</th></tr>
  </thead>
  <tbody>
    <tr><td align="center">1</td><td>L MF</td><td>L PF</td><td align="right">2</td><td align="right">0.69</td><td align="right">0.69</td></tr>
    <tr><td align="center">1</td><td>R LOC</td><td>L PF</td><td align="right">3</td><td align="right">0.55</td><td align="right">0.55</td></tr>
    <tr><td align="center">1</td><td>L LOC</td><td>L PF</td><td align="right">4</td><td align="right">1.01</td><td align="right">1.01</td></tr>
    <tr><td align="center">1</td><td>L Pul</td><td>L PF</td><td align="right">5</td><td align="right">0.86</td><td align="right">0.86</td></tr>
    <tr><td align="center">1</td><td colspan="5" align="center">(269 more cells in <code>compare.csv</code>)</td></tr>
    <tr><td align="center">1</td><td>L smIPS</td><td>L pvIPS</td><td align="right">321</td><td align="right">0.48</td><td align="right">0.48</td></tr>
    <tr><td align="center">1</td><td>L pIPS</td><td>L pvIPS</td><td align="right">322</td><td align="right">1.09</td><td align="right">1.09</td></tr>
    <tr><td align="center">1</td><td>L avIPS</td><td>L pvIPS</td><td align="right">323</td><td align="right">0.08</td><td align="right">0.08</td></tr>
    <tr><td align="center">5</td><td>L PF</td><td>L MF</td><td align="right">343</td><td align="right">0.19</td><td align="right">0.19</td></tr>
    <tr><td align="center">5</td><td>L PF</td><td>R LOC</td><td align="right">361</td><td align="right">0.18</td><td align="right">0.18</td></tr>
    <tr><td align="center">5</td><td>L MF</td><td>R LOC</td><td align="right">362</td><td align="right">0.21</td><td align="right">0.21</td></tr>
    <tr><td align="center">5</td><td>L PF</td><td>L LOC</td><td align="right">379</td><td align="right">0.11</td><td align="right">0.11</td></tr>
    <tr><td align="center">5</td><td colspan="5" align="center">(116 more cells in <code>compare.csv</code>)</td></tr>
    <tr><td align="center">5</td><td>L smIPS</td><td>L pvIPS</td><td align="right">645</td><td align="right">0.05</td><td align="right">0.05</td></tr>
    <tr><td align="center">5</td><td>L pIPS</td><td>L pvIPS</td><td align="right">646</td><td align="right">0.25</td><td align="right">0.25</td></tr>
    <tr><td align="center">5</td><td>L avIPS</td><td>L pvIPS</td><td align="right">647</td><td align="right">0.06</td><td align="right">0.06</td></tr>
    <tr><td align="center">9</td><td>L MF</td><td>L PF</td><td align="right">650</td><td align="right">0.08</td><td align="right">0.08</td></tr>
    <tr><td align="center">9</td><td>R LOC</td><td>L PF</td><td align="right">651</td><td align="right">0.04</td><td align="right">0.04</td></tr>
    <tr><td align="center">9</td><td>L LOC</td><td>L PF</td><td align="right">652</td><td align="right">0.04</td><td align="right">0.04</td></tr>
    <tr><td align="center">9</td><td>L Pul</td><td>L PF</td><td align="right">653</td><td align="right">0.05</td><td align="right">0.05</td></tr>
    <tr><td align="center">9</td><td colspan="5" align="center">(287 more cells in <code>compare.csv</code>)</td></tr>
    <tr><td align="center">9</td><td>L smIPS</td><td>L pvIPS</td><td align="right">969</td><td align="right">0.01</td><td align="right">0.01</td></tr>
    <tr><td align="center">9</td><td>L pIPS</td><td>L pvIPS</td><td align="right">970</td><td align="right">0.07</td><td align="right">0.07</td></tr>
    <tr><td align="center">9</td><td>L avIPS</td><td>L pvIPS</td><td align="right">971</td><td align="right">0.05</td><td align="right">0.05</td></tr>
  </tbody>
</table>

## Supporting observations (`python checks.py`)

1. **Plain cells of the reproduced tables look unlike those of their Experiment 2 counterparts.**
   The plain cells of Table 1 have median 0.58 and none is 0. In the GC tables 2–4 the medians
   are 0.03, 0.11 and 0.07, with 51, 24 and 39 zeros, and the diagonal is printed as 0. Split
   into ten equal bins, Table 1's plain cells hold 21–44 per bin; Table 2's hold 205 in the
   lowest bin. Table 5's plain cells (median 0.17) against Table 6's (median 0.01) show the same
   difference.
2. **The CPGC tables 10–12 look like Table 9 but are not reproduced.** Their plain cells are spread
   evenly between 0 and 0.08, 0.09 and 0.10 (medians 0.04, 0.05, 0.05), as in Table 9. See "Not
   explained".
3. **The reported 2D correlations between matrices.** Recomputed from the printed tables (GC and
   CPGC: MATLAB `corr2` over the 324 cells, blank diagonal as 0; FC: the 153 printed
   upper-triangle cells), 11 of the 12 values in the Results agree with the paper's figure at
   the precision it prints.
   - VI, Experiment 1 vs 2: GC 0.971 (paper "r = 0.97"), FC 0.629 ("r = 0.63"), CPGC 0.762
     ("r = 0.76").
   - With the plain cells of Table 1 or Table 5 set to 0, the first two would be 0.988 and 0.711,
     and VI vs unfamiliar HS in GC would be 0.008 instead of the printed tables' −0.006
     (paper "r = -0.01"). The reported correlations therefore agree with matrices that contain
     the generated cells. For CPGC the plain cells are too small to change r (0.762 either way).
   - The one that differs: FC VI vs unfamiliar HS (Tables 5 and 7) gives 0.193, against the
     paper's "r = 0.36" (0.302 with Table 5's plain cells set to 0).
4. **Table 5's three plain cells that do not reproduce are large.** Row L PF, columns L PCS,
   L pIPS and L avIPS print 0.39, 0.46 and 0.38 in plain type. They are the only plain cells of
   Table 5 above 0.30, and all three exceed the table's smallest bold correlation (0.33). Tables
   6–8 have no plain cell above their smallest bold value.
5. **Table 5's layout.** Its header row has 18 region names and no empty corner cell, while each
   row has a label and 17 values. Read as an upper triangle, like Tables 6–8, the values belong to
   columns 2–18, and with that reading the FC correlation with Table 6 is the paper's 0.63.

## Figures

Figures 1 and 2 draw only the significant paths, the bold cells of the tables, which the
generator does not reproduce. They show none of the reproduced values, so there is no figure
comparison.

## Not explained

- **The bold cells.** None of the 69 significant cells of Tables 1, 5 and 9 equals the stream
  (`replay.py`). They may be the analysis's own path weights; nothing here tests that.
- **Three plain cells of Table 5** (row L PF: 0.39, 0.46, 0.38; generated 0.06, 0.21, 0.19).
  They may be values left from another source, or cells whose bold type was lost.
- **Draw 0.** One draw precedes Table 1's matrix; its use is unknown.
- **The other nine matrices (Tables 2–4, 6–8, 10–12).** `screen/search_matrices.py` fits
  value = a + b × draw at every offset of the first 16,000 draws, for every seed of MATLAB's v5
  uniform and normal generators (1,105 seeds each), its v4 uniform generator (1,105 seeds) and
  the Mersenne Twister of MATLAB `rng(s)` and NumPy (1,107 seeds), with each matrix filled column
  by column or row by row. With fitted constants it recovers the three controls (Table 1: 274 of
  276 cells, Table 5: 119 of 126, Table 9: 293 of 294, all seed 0 at draws 1, 325 and 649). For
  the other nine its best fits are flat lines (b near 0) that match at most 71 cells: a constant
  near 0.045 is within 0.0051 of every cell printed as 0.04 or 0.05 (36 + 35 in Table 11)
  (`screen/search_matlab_v5.txt`, `screen/search_matlab_v4_and_twister.txt`). The rngdetect
  screen cannot be used for this: it misses even Table 9, whose two-decimal values between 0 and
  0.10 take only 11 levels (`screen/rngdetect_table9/`, no hits for
  `screen/table_9_positive_control.csv`).
  Tables 10–12 look like Table 9 (observation 2) and could come from another generator, seed or
  arrangement not tried here.

## Open checks

- Ask the authors for the connectivity matrices behind Tables 1, 5 and 9, and for the code that
  wrote the tables.
- Look for an earlier version of these tables (a conference abstract or thesis by the first
  author); none was searched for here.
- Check the GC and CPGC significance thresholds: every plain cell of Table 1 is below 1.13 and
  every bold cell above 1.58, while in Tables 2–4 plain and bold values meet (1.25 vs 1.35,
  1.26 vs 1.32, 1.37 vs 1.22).

## Status

- Found with `rngdetect` version 0.6.1 (Europe PMC table screen, 2026-12-20).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.
- This repository documents a reproducible numerical match. It does not establish how or why the
  values entered the paper.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Opus 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

## Technical notes

- Stream positions are 0-based: draw *k* is `u(k+1)` in MATLAB after `u = rand(973, 1)`.
- MATLAB's v5 uniform generator (`rand('state', s)`) is a different generator from the Mersenne
  Twister of `rng(s)`; MATLAB still runs it when the old syntax is used. GNU Octave's
  `rand('state', 0)` selects Octave's own Mersenne Twister, so Octave cannot regenerate the
  stream. The first three draws are 0.9501, 0.2311 and 0.6068.
- `replay.py` compares `f"{generated:.2f}"` with the printed value; the tables drop trailing
  zeros (0.5 for 0.50).

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table 1, column | `matlab_v5:uniform`, seed 0, value = `0 + 1.13 * draw` | — | 2–18 | 17 of 17 |
| F1B2 | Table 1, column | `matlab_v5:uniform`, seed 0, value = `-0.002 + 1.136 * draw` | — | 307–323 | 16 of 16 |
| F1B3 | Table 1, column | `matlab_v5:uniform`, seed 0, value = `0 + 1.13 * draw` | — | 21–36 | 16 of 16 |
| F1B4 | Table 1, column | `matlab_v5:uniform`, seed 0, value = `0 + 1.13 * draw` | — | 271–285 | 15 of 15 |
| F1B5 | Table 1, column | `matlab_v5:uniform`, seed 0, value = `0 + 1.13 * draw` | — | 289–303 | 15 of 15 |
| F1B6 | Table 1, column | `matlab_v5:uniform`, seed 0, value = `0 + 1.13 * draw` | — | 253–266 | 14 of 14 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this description |
| `tables_1_to_12.csv` | every printed cell of Tables 1–12: table, analysis, row, column, printed value, bold |
| `matlab_v5_rand_state0_draws.txt` | draws 0–972 of `rand('state', 0)`, exported from MATLAB R2026b |
| `export_draws.m` | the MATLAB lines that write that file |
| `replay.py` | regenerates Tables 1, 5 and 9 with NumPy and compares every cell; writes `compare.csv`; exits non-zero on any mismatch |
| `replay.m` | the same in MATLAB or GNU Octave |
| `checks.py` | checks that need no generator: value ranges, distributions, the paper's 2D correlations |
| `compare.csv` | every printed cell of Tables 1, 5 and 9: draw, published, generated (exact) and diff |
| `screen/search_matrices.py`, `screen/search_*.txt` | the search of the other nine tables and its output |
| `screen/table_9_positive_control.csv`, `screen/rngdetect_table9/` | Table 9's plain cells and the rngdetect screen's (empty) result for them |
| `requirements.txt` | Python requirements |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
octave --no-gui replay.m
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Acknowledgments). "This work was supported by research grants from the NIH (R01 EY12440 and K24 EY17332 to KS, and R01 EB002009 to XH) and NSF (BCS-0519417 to KS). Support to KS from the Veterans Administration is also gratefully acknowledged."
