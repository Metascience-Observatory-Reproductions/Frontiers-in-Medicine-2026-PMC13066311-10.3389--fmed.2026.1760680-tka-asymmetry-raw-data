# Reproducing data in "Rehabilitation-oriented assessment of functional asymmetry and sensorimotor deficits following total knee arthroplasty: implications for therapeutic strategies in musculoskeletal care" with a random number generator

**Summary**

- The supplementary workbook (`Table_1.xlsx`, 125 rows, 14 columns) has **all 1,750 cells reproduced** by one stream of NumPy's legacy generator, `np.random.seed(42)`: 1,500 two-decimal measurements (12 columns) and 250 category labels (2 columns).
- Each measurement column is `np.random.normal(mean, sd, 125)` rounded to 2 decimals, with the "Mean ± SD" printed in Table 1 as parameters. Sex and surgical side are `np.random.choice` with the Table 1 percentages as probabilities.
- The paper presents the workbook as "The complete raw dataset used for statistical analysis". It does not say the values were simulated.
- The printed means and SDs are the generator's parameters, not the workbook's own: 0 of 12 means and 0 of 12 SDs match, and the workbook's sex and side counts differ from Table 1. Correlations and regressions computed from the workbook are far from those in the Results and Table 2.

## Paper

Koura G. M., Elshiwi A. M. F., Reddy R. S., Ali Z. A., Al-Essa T. M. A., Alahmari E. A. M., Asiri H. A. A., Asiri B. M. A., El Melhat A. M. "Rehabilitation-oriented assessment of functional asymmetry and sensorimotor deficits following total knee arthroplasty: implications for therapeutic strategies in musculoskeletal care." *Frontiers in Medicine* 2026; 13: 1760680.
[doi:10.3389/fmed.2026.1760680](https://doi.org/10.3389/fmed.2026.1760680) ·
[Europe PMC](https://europepmc.org/article/PMC/PMC13066311).

## Important

Findings discussed in this README file are presented for informational purposes only. Nothing shown or expressed is intended to be an accusation of misconduct against any party, nor should be used in place of an independent investigation by responsible authorities. We believe the material included here is accurate; however, this material has not been independently verified, audited, or tested. We cannot and do not guarantee that it is error-free. Everything here is based on publicly available information, which may be incomplete or in error. Additional information, such as raw data or clarification by the authors, could affect the information presented and any concerns expressed. So far as we know, none of the authors involved in the production of this material have any financial conflicts of interest with the research or researchers discussed.

## Dataset

`Table_1.xlsx` (one sheet, "Sheet1", 125 patient rows) is the paper's supplementary file; it is transcribed in `PMC13066311-tka-asymmetry-raw-data.csv` with the workbook's own column names. What the paper says the data are:

- Methods, Participants: "Participants were recruited through consecutive sampling from patients attending routine follow-up appointments or those referred to rehabilitation services at the university-affiliated clinic’s outpatient department." Inclusion: "individuals aged 55–80 years who were between 6 and 12 months post-TKA".
- Methods, Participants: "The complete raw dataset used for statistical analysis is provided as" a "Supplementary Table" "to ensure transparency and reproducibility."
- Data availability statement: "The original contributions presented in this study are included in this article".
- Table 1 caption: "Demographic, clinical, and functional characteristics of the sample."
- Results: "Participants ( N = 125) had a mean age of 68.34 years (SD = 6.12), with a slight female predominance (58.40%)".

The article does not use the words "simulated", "synthetic" or "seed", and mentions no random generation of any values.

## Finding

The workbook is reproduced by this program (shown in Python; the paper names no generator language and says its statistics used "IBM SPSS Statistics, Version 24.0"):

```python
import numpy as np

np.random.seed(42)
age   = np.random.normal(68.34, 6.12, 125)
sex   = np.random.choice(["Male", "Female"], 125, p=[0.416, 0.584])
bmi   = np.random.normal(28.76, 3.45, 125)
side  = np.random.choice(["Right", "Left"], 125, p=[0.52, 0.48])
time  = np.random.normal(8.23, 1.91, 125)       # Time Since Surgery (months)
comor = np.random.normal(1.76, 1.12, 125)       # Comorbidity Count
tug   = np.random.normal(10.43, 1.67, 125)
cst   = np.random.normal(12.36, 3.25, 125)      # 30CST (reps)
adl   = np.random.normal(71.82, 13.58, 125)     # KOOS-ADL
func  = np.random.normal(69.44, 12.79, 125)     # KOOS-Function ("Sport/Rec" in the paper)
slsst = np.random.normal(2.15, 1.02, 125)       # SLSST Asymmetry (reps)
step  = np.random.normal(3.28, 1.27, 125)       # Step-Down Asymmetry (steps)
reach = np.random.normal(67.12, 5.96, 125)      # mSEBT Anterior Reach (%)
asym  = np.random.normal(4.33, 1.51, 125)       # mSEBT Asymmetry (cm)
# every measurement column is printed as round(x, 2)
```

- The columns are drawn in the workbook's column order from a single seed, with nothing in between.
- All 12 measurement columns are normal draws, and each (mean, SD) is the pair printed in Table 1 for that variable. Nothing is clipped (see observations 4 and 5).
- The category probabilities are Table 1's percentages: 41.6% male and 52% right-sided surgery. The workbook's realised counts differ from the printed counts (observation 2).
- There are no derived columns, and the paper does not say the values were simulated.

Run `python replay.py`; it prints, for each column, "125 of 125 reproduced" and ends with:

`1750 of 1750 cells reproduced.`

## Published vs generated values

Generated values are rounded to 2 decimals as printed; all columns, rows, unrounded values and differences are in `compare.csv`. First five and last two rows, ten of fourteen columns:

<table>
<tr><th rowspan="2">sheet row</th><th colspan="2">Age</th><th colspan="2">Sex</th><th colspan="2">BMI</th><th colspan="2">Surgical Side</th><th colspan="2">Time Since Surgery (months)</th><th colspan="2">Comorbidity Count</th><th colspan="2">TUG (s)</th><th colspan="2">30CST (reps)</th><th colspan="2">KOOS-ADL</th><th colspan="2">KOOS-Function</th></tr>
<tr><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th><th>published</th><th>generated</th></tr>
<tr><td>2</td><td>71.38</td><td>71.38</td><td>Male</td><td>Male</td><td>36.32</td><td>36.32</td><td>Right</td><td>Right</td><td>8.93</td><td>8.93</td><td>3.64</td><td>3.64</td><td>10.97</td><td>10.97</td><td>16.94</td><td>16.94</td><td>51.10</td><td>51.10</td><td>75.54</td><td>75.54</td></tr>
<tr><td>3</td><td>67.49</td><td>67.49</td><td>Female</td><td>Female</td><td>27.33</td><td>27.33</td><td>Right</td><td>Right</td><td>6.43</td><td>6.43</td><td>2.13</td><td>2.13</td><td>8.34</td><td>8.34</td><td>19.83</td><td>19.83</td><td>62.42</td><td>62.42</td><td>70.42</td><td>70.42</td></tr>
<tr><td>4</td><td>72.30</td><td>72.30</td><td>Male</td><td>Male</td><td>29.04</td><td>29.04</td><td>Left</td><td>Left</td><td>7.25</td><td>7.25</td><td>1.51</td><td>1.51</td><td>11.97</td><td>11.97</td><td>11.18</td><td>11.18</td><td>71.20</td><td>71.20</td><td>53.03</td><td>53.03</td></tr>
<tr><td>5</td><td>77.66</td><td>77.66</td><td>Male</td><td>Male</td><td>25.68</td><td>25.68</td><td>Right</td><td>Right</td><td>6.21</td><td>6.21</td><td>2.69</td><td>2.69</td><td>10.12</td><td>10.12</td><td>10.91</td><td>10.91</td><td>75.12</td><td>75.12</td><td>82.18</td><td>82.18</td></tr>
<tr><td>6</td><td>66.91</td><td>66.91</td><td>Male</td><td>Male</td><td>27.60</td><td>27.60</td><td>Left</td><td>Left</td><td>8.11</td><td>8.11</td><td>-0.72</td><td>-0.72</td><td>9.56</td><td>9.56</td><td>17.08</td><td>17.08</td><td>68.54</td><td>68.54</td><td>63.12</td><td>63.12</td></tr>
<tr><td>125</td><td>59.76</td><td>59.76</td><td>Female</td><td>Female</td><td>30.46</td><td>30.46</td><td>Right</td><td>Right</td><td>7.56</td><td>7.56</td><td>2.42</td><td>2.42</td><td>12.21</td><td>12.21</td><td>18.36</td><td>18.36</td><td>76.53</td><td>76.53</td><td>49.07</td><td>49.07</td></tr>
<tr><td>126</td><td>71.93</td><td>71.93</td><td>Male</td><td>Male</td><td>29.07</td><td>29.07</td><td>Right</td><td>Right</td><td>8.27</td><td>8.27</td><td>1.41</td><td>1.41</td><td>9.57</td><td>9.57</td><td>8.88</td><td>8.88</td><td>71.18</td><td>71.18</td><td>75.07</td><td>75.07</td></tr>
</table>

## Supporting observations (`python checks.py`)

1. **Printed means and SDs are the generator's parameters.** For all 12 measurement columns Table 1's "Mean ± SD" equals the generator's (mean, sd); the workbook's own mean and SD at 2 decimals equal the printed ones in 0 of 12 and 0 of 12. Example: Age printed 68.34 ± 6.12, workbook 67.90 ± 5.70.
2. **Category counts.** Table 1 prints sex 52 male / 73 female and surgical side 65 right / 60 left. The workbook has 49 / 76 and 56 / 69. The printed counts are 41.6% and 52% of 125; the workbook's are realised draws.
3. **Printed 95% CIs.** Table 1's CIs equal mean ± 1.96 × SD / √125 (from the printed mean and SD) in 0 of 12 rows at 2 decimals; the printed half-widths are 0.005 to 0.318 larger (BMI: 0.870 against 0.605). The paper does not state how the CI was computed.
4. **Inclusion criteria.** Inclusion was age 55–80 years and 6–12 months after surgery. The workbook has 2 of 125 ages outside 55–80 (range 52.31–83.42) and 17 of 125 times since surgery outside 6–12 months (range 3.51–14.11).
5. **Values outside the measures' definitions.** KOOS-ADL has 1 value above 100 (100.91) and KOOS-Function 2 (max 100.64) on a "0–100 scale". Comorbidity Count has 125 of 125 non-integer values and 7 negative ones (minimum −1.26); 30CST repetitions are non-integer in 125 of 125 rows; SLSST asymmetry ("absolute inter-limb difference in repetitions") is non-integer in 123 and negative in 1; Step-Down asymmetry is non-integer in 124 and negative in 1; mSEBT asymmetry (cm) is negative in 1.
6. **Correlations.** The paper reports TUG vs 30CST r = −0.72 and KOOS subscales r = 0.76; the workbook gives 0.160 and 0.000. For asymmetry measures against TUG, 30CST and the KOOS scores the paper reports |r| of 0.38 to 0.51; the workbook gives −0.224 to 0.145. None of the 66 column pairs has |r| above 0.30, as expected for independent draws.
7. **Table 2 regressions.** Refitted by ordinary least squares on the workbook with the seven predictors of Table 2, the TUG model gives R² 0.083 (paper 0.48) and the KOOS-ADL model R² 0.096 (paper 0.53); the paper's F(7, 117) values are 15.72 and 17.85, the workbook's 1.52 and 1.78.
8. **Table 3 against Table 1.** The group-size-weighted means of Table 3 (60 high, 65 low asymmetry) are close to Table 1's overall means (TUG 10.46 vs 10.43; KOOS-ADL 71.60 vs 71.82), so Table 3 is consistent with Table 1, not with the workbook.

## Not explained

- The workbook has no asymmetry-group variable, so Table 3 (high vs low asymmetry, n = 60 / 65) and Figure 3 cannot be recomputed. Nothing in the workbook reproduces Tables 2 and 3 or the correlations of Figure 1 (observations 6 and 7).
- The p-values in Table 1 are for tests the paper does not specify; they were not recomputed.
- The screen's finding covered 1,499 cells: it did not see the two text columns and listed BMI from its second row (see Technical notes). Both are reproduced here.
- Why the Table 1 figures coincide with the generator's parameters rather than the workbook's own statistics is not established here. The paper does not discuss it.

## Open checks

- Whether an earlier version of this work (a thesis, preprint or conference paper) exists was not searched; a comparison of its table with this one has not been made.

## Status

- Found with `rngdetect` version 0.1.0 (PMC Open Access supplementary-spreadsheet screen, 2026-11-11).
- Reviewer verdict: *pending*.
- The authors and the journal have not been contacted.

The repository documents a reproducible numerical match and does not establish how or why the values entered the paper.

## Technical notes

- NumPy's legacy `normal` uses the polar method, which draws pairs of normals and caches the second of each pair. After Age's 125 draws (an odd number) one cached variate remains; the next call that draws normals, BMI, returns it first, and the 125 uniform doubles used in between by `choice` for Sex do not disturb it. In the screen's stream positions this appears as BMI starting at its second row and a gap of 99 normals before Time Since Surgery. `replay.py` simply runs the program above in order.
- `np.random.choice(a, size, p=p)` draws `size` uniform doubles; the first label is chosen when a draw is below its probability.
- The kit below lists the numeric columns as separate blocks (stream positions 0 to 1695); they are one stream.

## Related reproductions

Same author family name and given-name initial and King Khalid University in both articles; screen output only, not replayed here.

- Related flagged paper (reproduction repo prepared locally, not yet on GitHub): Alkhamis BA et al. 2025, *Journal of Orthopaedic Surgery and Research*, [10.1186/s13018-025-05572-y](https://doi.org/10.1186/s13018-025-05572-y); shared authors Koura, Reddy.
- Related flagged paper (no reproduction repo yet): ALMohiza MA et al. 2025, *Journal of Orthopaedic Surgery and Research*, [10.1186/s13018-025-05683-6](https://doi.org/10.1186/s13018-025-05683-6); shared authors Reddy.
- Related flagged paper (reproduction repo prepared locally, not yet on GitHub): Alqahtani TA et al. 2025, *Journal of Orthopaedic Surgery and Research*, [10.1186/s13018-025-06054-x](https://doi.org/10.1186/s13018-025-06054-x); shared authors Reddy.
- Related flagged paper (no reproduction repo yet): Alkhamis BA et al. 2024, *PLOS ONE*, [10.1371/journal.pone.0298625](https://doi.org/10.1371/journal.pone.0298625); shared authors Koura, Reddy.
- Related flagged paper (no reproduction repo yet): Anand S et al. 2025, *PLOS One*, [10.1371/journal.pone.0323457](https://doi.org/10.1371/journal.pone.0323457); shared authors Koura, Reddy.
- Related flagged paper (no reproduction repo yet): Kardm SM et al. 2025, *Frontiers in Aging Neuroscience*, [10.3389/fnagi.2025.1615399](https://doi.org/10.3389/fnagi.2025.1615399); shared authors Reddy.
- Related flagged paper (no reproduction repo yet): Reddy RS et al. 2025, *Frontiers in Neurology*, [10.3389/fneur.2025.1601778](https://doi.org/10.3389/fneur.2025.1601778); shared authors Reddy.
- Related flagged paper (no reproduction repo yet): Koura G et al. 2025, *Frontiers in Pediatrics*, [10.3389/fped.2025.1595125](https://doi.org/10.3389/fped.2025.1595125); shared authors Ali, Elshiwi, Koura, Reddy.
- Related flagged paper (no reproduction repo yet): Alkhamis BA et al. 2025, *Frontiers in Psychiatry*, [10.3389/fpsyt.2025.1610894](https://doi.org/10.3389/fpsyt.2025.1610894); shared authors Koura, Reddy.
- Related flagged paper (no reproduction repo yet): Reddy RS et al. 2024, *Frontiers in Public Health*, [10.3389/fpubh.2024.1415882](https://doi.org/10.3389/fpubh.2024.1415882); shared authors Koura, Reddy.
- Related flagged paper (no reproduction repo yet): Alshahrani A et al. 2025, *Frontiers in Public Health*, [10.3389/fpubh.2025.1497079](https://doi.org/10.3389/fpubh.2025.1497079); shared authors Reddy.
- Related flagged paper (no reproduction repo yet): Reddy RS et al. 2024, *PeerJ*, [10.7717/peerj.17630](https://doi.org/10.7717/peerj.17630); shared authors Koura, Reddy.
- Related flagged paper (no reproduction repo yet): Reddy RS et al. 2025, *PeerJ*, [10.7717/peerj.20372](https://doi.org/10.7717/peerj.20372); shared authors Koura, Reddy.

## About this reproduction

> This repository documents one paper. A short script reproduces values that the paper
> presents as data or results exactly from a standard random-number generator with a
> well-known seed. The scripts are self-contained (NumPy, and MATLAB/GNU Octave or R where the
> authors probably used that language), so you do not need to trust any detection tool: run
> them and compare the output with the published values.
>
> The match was replayed independently and reviewed against the paper's text. The scripts and
> this write-up were prepared with AI assistance (Claude Sonnet 5.5); `replay.py` fails unless every
> cell it reports as reproduced equals the published value, and any published cell that does
> not reproduce is listed under "Not explained".
>
> **Reading it.** A reproduced column shows that the published numbers equal a generator's
> output. It does not show how they got there. There can be innocent explanations, such as a
> placeholder table left in by mistake, a disclosed simulation we missed, or undisclosed
> anonymisation. The sections above state what the paper says about the values and what is
> still unexplained.

<!-- rngdetect-kit:start -->
## Generator details

Every block the `rngdetect` screen matched in this paper, with the call that regenerates it.
`rngdetect_replay_kit/` replays each block in a fresh session and checks it cell by cell against the
published values (`published_values.csv` gives each value's sheet and cell). The kit is
written automatically from the screen's fits and covers only those blocks; the sections above
cover the rest of the reproduction.

| block | where | Python (NumPy) | MATLAB / R | stream positions | values reproduced |
|---|---|---|---|---|---|
| F1B1 | Table_1.xlsx [Sheet1], column 'Age' | `np.random.seed(42)`, then `np.random.normal(68.34, 6.12, 125)` | — | 0–124 | 125 of 125 |
| F1B2 | Table_1.xlsx [Sheet1], column 'Time Since Surgery (months)' | `np.random.seed(42)`, then `np.random.normal(8.23, 1.91, 571)` | — | 446–570 | 125 of 125 |
| F1B3 | Table_1.xlsx [Sheet1], column 'Comorbidity Count' | `np.random.seed(42)`, then `np.random.normal(1.76, 1.12, 696)` | — | 571–695 | 125 of 125 |
| F1B4 | Table_1.xlsx [Sheet1], column 'TUG (s)' | `np.random.seed(42)`, then `np.random.normal(10.43, 1.67, 821)` | — | 696–820 | 125 of 125 |
| F1B5 | Table_1.xlsx [Sheet1], column '30CST (reps)' | `np.random.seed(42)`, then `np.random.normal(12.36, 3.25, 946)` | — | 821–945 | 125 of 125 |
| F1B6 | Table_1.xlsx [Sheet1], column 'KOOS-ADL' | `np.random.seed(42)`, then `np.random.normal(71.82, 13.58, 1071)` | — | 946–1070 | 125 of 125 |
| F1B7 | Table_1.xlsx [Sheet1], column 'KOOS-Function' | `np.random.seed(42)`, then `np.random.normal(69.44, 12.79, 1196)` | — | 1071–1195 | 125 of 125 |
| F1B8 | Table_1.xlsx [Sheet1], column 'SLSST Asymmetry (reps)' | `np.random.seed(42)`, then `np.random.normal(2.15, 1.02, 1321)` | — | 1196–1320 | 125 of 125 |
| F1B9 | Table_1.xlsx [Sheet1], column 'Step-Down Asymmetry (steps)' | `np.random.seed(42)`, then `np.random.normal(3.28, 1.27, 1446)` | — | 1321–1445 | 125 of 125 |
| F1B10 | Table_1.xlsx [Sheet1], column 'mSEBT Anterior Reach (%)' | `np.random.seed(42)`, then `np.random.normal(67.12, 5.96, 1571)` | — | 1446–1570 | 125 of 125 |
| F1B11 | Table_1.xlsx [Sheet1], column 'mSEBT Asymmetry (cm)' | `np.random.seed(42)`, then `np.random.normal(4.33, 1.51, 1696)` | — | 1571–1695 | 125 of 125 |
| F1B12 | Table_1.xlsx [Sheet1], column 'BMI' | `np.random.seed(42)`, then `np.random.random_sample()`, then `np.random.normal(28.76, 3.45, 348)` | — | 224–347 | 124 of 124 |

- **Stream positions** are 0-based draws after seeding. A block starting at position *k* takes
  the values that follow the first *k* draws; the code draws through the block's last position
  and keeps the block's slice (see `replay.py`).
- **Consecutive blocks.** Blocks under one seed whose positions follow on from each other are
  consistent with one run of the generator drawing them in order.
- **Normal draws** count standard-normal values (NumPy's legacy polar method, generated in pairs).
<!-- rngdetect-kit:end -->

## Files

| file | contents |
|---|---|
| `README.md` | this write-up |
| `PMC13066311-tka-asymmetry-raw-data.csv` | the supplementary workbook `Table_1.xlsx`, transcribed (125 rows, 14 columns) |
| `replay.py` | regenerates every cell with NumPy only, writes `compare.csv`, exits non-zero on any mismatch |
| `compare.csv` | published, generated (exact) and difference for each cell |
| `checks.py` | consistency checks that need no generator (observations 1 to 8) |
| `requirements.txt` | `numpy` |
| `sources/` | the downloaded workbook; not committed |
| `rngdetect_replay_kit/` | the `rngdetect` replay kit: `published_values.csv` (each matched value with its sheet and cell), `replay.py`, and the `compare.csv` they write |

## Run

```
pip install -r requirements.txt
python replay.py
python checks.py
cd rngdetect_replay_kit && python replay.py
```

**Funding stated** (Funding statement). "The author(s) declared that financial support was received for this work and/or its publication. This work was supported by Deanship of Research and Graduate Studies, King Khalid University project no: RGP: 2/336/46."
