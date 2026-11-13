"""Consistency checks on the supplementary Table_1.xlsx values; no random-number generator needed.

Printed figures are copied from the article (Table 1, Table 2, Table 3, Results text).
"""
import csv
import math
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
with open(HERE / "PMC13066311-tka-asymmetry-raw-data.csv", newline="") as f:
    rows = list(csv.DictReader(f))
N = len(rows)
num = [c for c in rows[0] if c not in ("Sex", "Surgical Side")]
X = {c: np.array([float(r[c]) for r in rows]) for c in num}
sex = np.array([r["Sex"] for r in rows])
side = np.array([r["Surgical Side"] for r in rows])

# Table 1: mean, SD, 95% CI printed in the paper
T1 = {
    "Age": (68.34, 6.12, 67.20, 69.48),
    "BMI": (28.76, 3.45, 27.89, 29.63),
    "Time Since Surgery (months)": (8.23, 1.91, 7.89, 8.57),
    "Comorbidity Count": (1.76, 1.12, 1.52, 2.00),
    "TUG (s)": (10.43, 1.67, 10.11, 10.75),
    "30CST (reps)": (12.36, 3.25, 11.66, 13.06),
    "KOOS-ADL": (71.82, 13.58, 69.24, 74.40),
    "KOOS-Function": (69.44, 12.79, 66.88, 72.00),
    "SLSST Asymmetry (reps)": (2.15, 1.02, 1.92, 2.38),
    "Step-Down Asymmetry (steps)": (3.28, 1.27, 2.97, 3.59),
    "mSEBT Anterior Reach (%)": (67.12, 5.96, 65.94, 68.30),
    "mSEBT Asymmetry (cm)": (4.33, 1.51, 4.03, 4.63),
}

print(f"rows: {N}; numeric columns: {len(num)}")

print("\n1. Table 1 mean and SD against the workbook's own mean and SD (2 decimals)")
nm = ns = 0
for c in num:
    m, s = round(X[c].mean(), 2), round(X[c].std(ddof=1), 2)
    pm, ps = T1[c][:2]
    nm += m == pm
    ns += s == ps
    print(f"   {c:30s} printed {pm:6.2f} +/- {ps:5.2f}   workbook {m:6.2f} +/- {s:5.2f}")
print(f"   means equal to the printed mean: {nm} of {len(num)}; SDs equal to the printed SD: {ns} of {len(num)}")

print("\n2. Category counts against Table 1")
nm_, nf_ = (sex == "Male").sum(), (sex == "Female").sum()
nr_, nl_ = (side == "Right").sum(), (side == "Left").sum()
print(f"   Sex male/female: workbook {nm_}/{nf_} ({100*nm_/N:.2f}%/{100*nf_/N:.2f}%); Table 1 52 (41.60%)/73 (58.40%)")
print(f"   Surgical side right/left: workbook {nr_}/{nl_} ({100*nr_/N:.2f}%/{100*nl_/N:.2f}%); Table 1 65 (52.00%)/60 (48.00%)")

print("\n3. Table 1 95% CI against mean +/- 1.96 * SD / sqrt(125) from the printed mean and SD")
okci = 0
for c in num:
    m, s, lo, hi = T1[c]
    h = 1.96 * s / math.sqrt(N)
    same = round(m - h, 2) == lo and round(m + h, 2) == hi
    okci += same
    print(f"   {c:30s} printed {lo:6.2f}-{hi:6.2f}  half-width {((hi-lo)/2):.3f}  formula {h:.3f}  {'equal' if same else 'differs'}")
print(f"   printed CIs equal to the formula: {okci} of {len(num)}")

print("\n4. Values against the paper's own definitions")
a, t = X["Age"], X["Time Since Surgery (months)"]
print(f"   Age: inclusion 55-80 years; workbook range {a.min():.2f}-{a.max():.2f}; outside: {((a<55)|(a>80)).sum()} of {N}")
print(f"   Time since surgery: inclusion 6-12 months; workbook range {t.min():.2f}-{t.max():.2f}; outside: {((t<6)|(t>12)).sum()} of {N}")
for c in ("KOOS-ADL", "KOOS-Function"):
    print(f"   {c}: scale 0-100; values above 100: {(X[c]>100).sum()} (max {X[c].max():.2f})")
for c in ("Comorbidity Count", "30CST (reps)", "SLSST Asymmetry (reps)", "Step-Down Asymmetry (steps)"):
    nonint = (X[c] != np.round(X[c])).sum()
    print(f"   {c}: counts; non-integer values {nonint} of {N}; negative values {(X[c]<0).sum()} (min {X[c].min():.2f})")
for c in ("mSEBT Asymmetry (cm)",):
    print(f"   {c}: described as an absolute difference; negative values {(X[c]<0).sum()} (min {X[c].min():.2f})")

print("\n5. Correlations: the Results text against the workbook")
def r(a_, b_):
    return float(np.corrcoef(X[a_], X[b_])[0, 1])
print(f"   TUG vs 30CST: paper r = -0.72; workbook r = {r('TUG (s)','30CST (reps)'):.3f}")
print(f"   KOOS-ADL vs KOOS-Function: paper r = 0.76; workbook r = {r('KOOS-ADL','KOOS-Function'):.3f}")
asym = ["SLSST Asymmetry (reps)", "Step-Down Asymmetry (steps)", "mSEBT Asymmetry (cm)"]
for tgt, lab in (("TUG (s)", "0.45 to 0.51"), ("30CST (reps)", "-0.38 to -0.42"),
                 ("KOOS-ADL", "-0.41 to -0.50"), ("KOOS-Function", "-0.41 to -0.50")):
    rs = [r(a_, tgt) for a_ in asym]
    print(f"   asymmetry measures vs {tgt}: paper r = {lab}; workbook r = {min(rs):.3f} to {max(rs):.3f}")
pairs = [(num[i], num[j]) for i in range(len(num)) for j in range(i + 1, len(num))]
big = max(pairs, key=lambda p: abs(r(*p)))
print(f"   largest |r| over all {len(pairs)} pairs of numeric columns: {r(*big):.3f} ({big[0]} vs {big[1]})")
print(f"   pairs with |r| > 0.30: {sum(abs(r(*p))>0.30 for p in pairs)} of {len(pairs)}")

print("\n6. Table 2 regression models refitted on the workbook (OLS, standardised)")
pred = ["Age", "Sex", "BMI", "Time Since Surgery (months)", "SLSST Asymmetry (reps)",
        "Step-Down Asymmetry (steps)", "mSEBT Asymmetry (cm)"]
cols = []
for p_ in pred:
    v = (sex == "Male").astype(float) if p_ == "Sex" else X[p_]
    cols.append((v - v.mean()) / v.std(ddof=1))
Z = np.column_stack([np.ones(N)] + cols)
for tgt, r2p, adjp, fp in (("TUG (s)", 0.48, 0.45, 15.72), ("KOOS-ADL", 0.53, 0.50, 17.85)):
    y = X[tgt]; y = (y - y.mean()) / y.std(ddof=1)
    beta, *_ = np.linalg.lstsq(Z, y, rcond=None)
    res = y - Z @ beta
    r2 = 1 - (res @ res) / (y @ y - N * y.mean() ** 2)
    k = len(pred)
    adj = 1 - (1 - r2) * (N - 1) / (N - k - 1)
    F = (r2 / k) / ((1 - r2) / (N - k - 1))
    print(f"   {tgt}: paper R2 {r2p}, adjusted {adjp}, F(7,117) {fp}; workbook R2 {r2:.3f}, adjusted {adj:.3f}, F {F:.2f}")
    print("     standardised betas (age, sex, BMI, time, SLSST, step-down, mSEBT asym): "
          + ", ".join(f"{b:.2f}" for b in beta[1:]))

print("\n7. Table 3 group means against Table 1 (n = 60 high, 65 low; the workbook has no group column)")
for lab, hi_, lo_, t1 in (("TUG (s)", 11.26, 9.73, 10.43), ("30CST (reps)", 11.52, 13.02, 12.36),
                          ("KOOS-ADL", 64.38, 78.26, 71.82), ("KOOS-Sport/Rec", 61.44, 76.08, 69.44)):
    w = (60 * hi_ + 65 * lo_) / 125
    print(f"   {lab:16s} weighted group mean {w:.2f}; Table 1 mean {t1}")
