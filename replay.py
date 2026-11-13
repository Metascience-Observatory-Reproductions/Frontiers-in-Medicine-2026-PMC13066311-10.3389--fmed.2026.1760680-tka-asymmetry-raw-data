"""Regenerate the supplementary Table_1.xlsx values of Koura et al. (Front. Med. 2026) with NumPy.

One legacy NumPy generator, np.random.seed(42), is drawn from in column order. The (mean, SD)
and the category probabilities are the figures printed in the paper's Table 1. Every cell is
compared with the transcription in PMC13066311-tka-asymmetry-raw-data.csv, and compare.csv
(published, generated, diff) is written. Exit status is non-zero unless every cell is reproduced.
"""
import csv
import sys
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
N = 125

# (column, mean, SD) from Table 1; None marks a categorical column (see below).
NORMAL = {
    "Age": (68.34, 6.12),
    "BMI": (28.76, 3.45),
    "Time Since Surgery (months)": (8.23, 1.91),
    "Comorbidity Count": (1.76, 1.12),
    "TUG (s)": (10.43, 1.67),
    "30CST (reps)": (12.36, 3.25),
    "KOOS-ADL": (71.82, 13.58),
    "KOOS-Function": (69.44, 12.79),
    "SLSST Asymmetry (reps)": (2.15, 1.02),
    "Step-Down Asymmetry (steps)": (3.28, 1.27),
    "mSEBT Anterior Reach (%)": (67.12, 5.96),
    "mSEBT Asymmetry (cm)": (4.33, 1.51),
}
# Draw order of the program (one stream, seeded once).
ORDER = ["Age", "Sex", "BMI", "Surgical Side", "Time Since Surgery (months)", "Comorbidity Count",
         "TUG (s)", "30CST (reps)", "KOOS-ADL", "KOOS-Function", "SLSST Asymmetry (reps)",
         "Step-Down Asymmetry (steps)", "mSEBT Anterior Reach (%)", "mSEBT Asymmetry (cm)"]

np.random.seed(42)
GEN = {}
for col in ORDER:
    if col == "Sex":
        GEN[col] = list(np.random.choice(["Male", "Female"], N, p=[0.416, 0.584]))
    elif col == "Surgical Side":
        GEN[col] = list(np.random.choice(["Right", "Left"], N, p=[0.52, 0.48]))
    else:
        mean, sd = NORMAL[col]
        GEN[col] = np.random.normal(mean, sd, N)

with open(HERE / "PMC13066311-tka-asymmetry-raw-data.csv", newline="") as f:
    rows = list(csv.DictReader(f))
assert len(rows) == N
cols = list(rows[0].keys())
assert sorted(cols) == sorted(ORDER), cols

out_cols = ["sheet_row"]
for c in cols:
    out_cols += [f"{c}_published", f"{c}_generated", f"{c}_diff"]
out = []
ok = {c: 0 for c in cols}
for i, row in enumerate(rows):
    rec = {"sheet_row": i + 2}
    for c in cols:
        g = GEN[c][i]
        if c in NORMAL:
            p = float(row[c])
            hit = abs(p - round(float(g), 2)) < 1e-9      # printed as round(x, 2)
            d = p - float(g)
            rec[f"{c}_published"] = repr(p)
            rec[f"{c}_generated"] = repr(float(g))
            rec[f"{c}_diff"] = "0" if d == 0 else f"{d:.2e}"
        else:
            p = row[c]
            hit = p == g
            rec[f"{c}_published"] = p
            rec[f"{c}_generated"] = g
            rec[f"{c}_diff"] = ""
        ok[c] += bool(hit)
    out.append(rec)

with open(HERE / "compare.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=out_cols)
    w.writeheader()
    w.writerows(out)

for c in ORDER:
    print(f"{c}: {ok[c]} of {N} reproduced")
tot = sum(ok.values())
print(f"{tot} of {N * len(cols)} cells reproduced.")
sys.exit(0 if tot == N * len(cols) else 1)
